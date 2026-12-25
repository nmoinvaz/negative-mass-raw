//! walkdump_mut: walkdump with a `--mutate=NAME` of the crate on every walk's options (#309).
//! walkdump: every step of `conical_global::walk::walk` on fixed cases, hashed over the bits of every f64 (x, the state's
//! hi and lo, n_rel, the estimate) and of the outcome. Two builds that print the same lines walked the same, bit for bit.
//! `walkdump` prints one line per case; `walkdump --full SUBSTRING` prints every step of the cases whose name contains it.
use conical_global::json;
use conical_global::model::{conical, Implicit, Mutation, NoEnds};
use conical_global::planted;
use conical_global::poly::PolyN;
use conical_global::scan::start_state;
use conical_global::walk::{walk, Est, Outcome, Walk, WalkOpts, S3};
use multishoot::{Plan, DD};

const FIS: [f64; 11] = [0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 4.0, -0.5, -1.0, -2.0];
const CS: [f64; 17] = [-3000.0, -1000.0, -300.0, -100.0, -30.0, -10.0, -3.0, -1.0, 0.0, 1.0, 3.0, 10.0, 30.0, 100.0, 300.0, 1000.0, 3000.0];
const F0S: [f64; 10] = [0.1, 0.25, 0.5, 0.75, 1.5, 2.0, 3.0, 5.0, -0.5, -2.0];
const F1S: [f64; 10] = [-100.0, -10.0, -1.0, -0.1, -0.01, 0.01, 0.1, 1.0, 10.0, 100.0];

struct Out {
    full: Option<String>,
    cases: usize,
}

fn b(x: f64) -> String {
    format!("{:016x}", x.to_bits())
}

fn est(e: &Est) -> String {
    format!("{} {} {} {} {}", b(e.r), b(e.gamma), b(e.resid), e.field, e.side)
}

fn outcome(o: &Outcome) -> String {
    match o {
        Outcome::End => "end".into(),
        Outcome::Singular { xstar, bar, est: e, x_last } => format!("singular {} {} {} {}", b(*xstar), b(*bar), est(e), b(*x_last)),
        Outcome::StepLimit => "steplimit".into(),
        Outcome::NonFinite { x } => format!("nonfinite {}", b(*x)),
    }
}

fn fnv(h: &mut u64, s: &str) {
    for c in s.bytes() {
        *h = (*h ^ c as u64).wrapping_mul(0x0000_0100_0000_01b3);
    }
}

impl Out {
    fn case(&mut self, name: String, w: &Walk) {
        self.cases += 1;
        let show = self.full.as_deref().is_some_and(|f| name.contains(f));
        let mut h = 0xcbf2_9ce4_8422_2325u64;
        for (i, s) in w.steps.iter().enumerate() {
            let st: Vec<String> = s.s.iter().map(|v| format!("{} {}", b(v.hi), b(v.lo))).collect();
            let line = format!("{} {} {} {}", b(s.x), st.join(" "), b(s.n_rel), s.est.as_ref().map(est).unwrap_or_else(|| "-".into()));
            fnv(&mut h, &line);
            fnv(&mut h, "\n");
            if show {
                println!("  {i} x={:e} {line}", s.x);
            }
        }
        let o = outcome(&w.outcome);
        fnv(&mut h, &o);
        if self.full.is_none() || show {
            println!("{name} steps={} hash={h:016x} last_x={:e} outcome={o} loc={}", w.steps.len(), w.last().x, json::loc(&w.loc));
        }
    }
}

fn mutated() -> WalkOpts {
    let name = std::env::args().find_map(|a| a.strip_prefix("--mutate=").map(String::from)).expect("--mutate=NAME");
    WalkOpts::mutated(&Mutation::from_name(&name).expect("a mutation of the crate"))
}

fn opts(rstop: f64) -> WalkOpts {
    let mut o = mutated();
    o.rstop = rstop;
    o
}

fn main() {
    let args: Vec<String> = std::env::args().skip(1).filter(|a| !a.starts_with("--mutate=")).collect();
    let full = (args.first().map(String::as_str) == Some("--full")).then(|| args[1].clone());
    let mut out = Out { full, cases: 0 };
    let m = Mutation::default();
    let eq = conical(m);
    // inward walks of #167's grid, the pass of record
    for &fi in &FIS {
        for &c in &CS {
            let s0 = start_state(fi, DD::from_f64(c), &m);
            let w = walk(&eq, &eq.n, s0, 200.0, -200.0, DD::from_f64(fi), &opts(1e-8));
            out.case(format!("inward fi={fi} c={c}"), &w);
        }
    }
    // piecewise inward walks (the landing rules), as `scan::verdict` cuts them
    for &fi in &FIS {
        for &c in &[-3.0, 0.0, 3.0] {
            let mut x = 200.0;
            let mut s = start_state(fi, DD::from_f64(c), &m);
            for t in [1e-2, 1e-4, 1e-6, -200.0] {
                let w = walk(&eq, &eq.n, s, x, t, DD::from_f64(fi), &opts(1e-6));
                out.case(format!("piece fi={fi} c={c} to={t:e}"), &w);
                if !matches!(w.outcome, Outcome::End) {
                    break;
                }
                x = t;
                s = w.last().s;
            }
        }
    }
    // forward walks from eta = 0
    for &f in &F0S {
        for &f1 in &F1S {
            let (fd, f1d) = (DD::from_f64(f), DD::from_f64(f1));
            let s0: S3 = [fd, f1d, -(f1d * f1d) / fd];
            for to in [200.0, -200.0] {
                let w = walk(&eq, &eq.n, s0, 0.0, to, fd, &opts(1e-8));
                out.case(format!("forward f={f} f1={f1} to={to}"), &w);
            }
        }
    }
    // the planted blow-ups of `conical_global plant blowup`
    let xstar = planted::dd(7321.0, 10000.0);
    let cases: [(&str, PolyN); 2] = [("cube", planted::blowup_cube()), ("sqrt", planted::blowup_sqrt())];
    for (name, poly) in cases {
        let peq = Implicit { n: poly.clone(), ends: NoEnds, skip_order: None };
        for dir in [-1.0f64, 1.0] {
            for d in [DD::from_f64(0.9), DD::from_f64(0.35)] {
                let x0d = if dir < 0.0 { xstar + d } else { xstar - d };
                let s = if name == "cube" {
                    let f = DD::ONE / d;
                    let f1 = if dir < 0.0 { -f * f } else { f * f };
                    [f, f1, (f * f * f).mul_f(2.0)]
                } else {
                    let c = planted::dd(17.0, 10.0);
                    let f = (c * d).sqrt();
                    let f1 = if dir < 0.0 { c / f.mul_f(2.0) } else { -c / f.mul_f(2.0) };
                    let f2 = -(f1 * f1) / f;
                    [f, f1, f2]
                };
                let x1 = if dir < 0.0 { -50.0 } else { 50.0 };
                let w = walk(&peq, &poly, s, x0d.hi, x1, DD::ZERO, &mutated());
                out.case(format!("blowup {name} dir={dir} d={}", d.hi), &w);
            }
        }
    }
    // the planted walks of `conical_global plant walk`
    let (alpha, a, bb) = (planted::dd(7.0, 10.0), planted::dd(13.0, 10.0), planted::dd(2.0, 5.0));
    for cubic in [false, true] {
        let poly = if cubic { planted::cubic_poly(alpha) } else { planted::linear_poly(alpha) };
        let peq = Implicit { n: poly.clone(), ends: NoEnds, skip_order: None };
        let mut o = mutated();
        o.plan = Plan { kt: 30, tol: 1e-32, hmax: 5.0 };
        let s0 = planted::exact(alpha, a, bb, DD::from_f64(-40.0));
        let w = walk(&peq, &poly, s0, -40.0, 40.0, alpha, &o);
        out.case(format!("plantwalk cubic={cubic}"), &w);
    }
    // the control paths of walk(): the flipped side test, the skipped order, the changed coefficient, the step limit
    for (tag, fi, c) in [("a", 1.0, 0.0), ("b", 2.0, 3000.0), ("c", -2.0, -3000.0)] {
        let s0 = start_state(fi, DD::from_f64(c), &m);
        let mut o = opts(1e-8);
        o.flip_side = true;
        let w = walk(&eq, &eq.n, s0, 200.0, -200.0, DD::from_f64(fi), &o);
        out.case(format!("flip_side {tag} fi={fi} c={c}"), &w);
        for name in ["n-drift", "eq-coeff"] {
            let mm = Mutation::from_name(name).unwrap();
            let meq = conical(mm);
            let w = walk(&meq, &meq.n, start_state(fi, DD::from_f64(c), &mm), 200.0, -200.0, DD::from_f64(fi), &opts(1e-8));
            out.case(format!("{name} {tag} fi={fi} c={c}"), &w);
        }
        let mut o = opts(1e-8);
        o.max_steps = 20;
        let w = walk(&eq, &eq.n, s0, 200.0, -200.0, DD::from_f64(fi), &o);
        out.case(format!("max_steps=20 {tag} fi={fi} c={c}"), &w);
    }
    if out.full.is_none() {
        println!("cases={}", out.cases);
    }
}
