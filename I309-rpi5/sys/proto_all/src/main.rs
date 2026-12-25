//! proto_all: a look ahead for #309's design, not the change. `walk_on_walker` is walk.rs's loop on multishoot's Walker,
//! outside the crate; the cases and the printed lines are walkdump's, so `diff` against walkdump's output of the same
//! feature set shows every walk that differs.
use conical_global::json;
use conical_global::model::{conical, Ends, Implicit, Mutation, NoEnds};
use conical_global::planted;
use conical_global::poly::{abs_dd, PolyN};
use conical_global::scan::start_state;
use conical_global::walk::{fit_radius, Est, Hist, LocStats, Outcome, Step, Walk, WalkOpts, S3};
use multishoot::implicit::{taylor_shift, Branch, Coefficients, ImplicitControl, Jets, Mono, StepNorm, Stop, Walker};
use multishoot::implicit::WalkOpts as MsOpts;
use multishoot::{Plan, DD};
use multishoot::taylor::{all_finite, step_size};
use multishoot::lane::DV;
use multishoot::{Equations, Fl, Work};

const FIS: [f64; 11] = [0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 4.0, -0.5, -1.0, -2.0];
const CS: [f64; 17] = [-3000.0, -1000.0, -300.0, -100.0, -30.0, -10.0, -3.0, -1.0, 0.0, 1.0, 3.0, 10.0, 30.0, 100.0, 300.0, 1000.0, 3000.0];
const F0S: [f64; 10] = [0.1, 0.25, 0.5, 0.75, 1.5, 2.0, 3.0, 5.0, -0.5, -2.0];
const F1S: [f64; 10] = [-100.0, -10.0, -1.0, -0.1, -0.01, 0.01, 0.1, 1.0, 10.0, 100.0];

struct Src<'a>(&'a PolyN);

impl Coefficients<DD> for Src<'_> {
    fn pattern(&self) -> Vec<Mono> {
        self.0.groups.iter().map(|g| (g.a, g.b, g.c)).collect()
    }
    fn jets(&self, x0: f64, _kt: usize, out: &mut Jets<DD>) {
        for (gi, g) in self.0.groups.iter().enumerate() {
            let deg = g.xp.iter().map(|&(m, _)| m).max().unwrap_or(0);
            let mut c = vec![DD::ZERO; deg + 1];
            for &(m, co) in &g.xp {
                c[m] = c[m] + co;
            }
            taylor_shift(&c, x0, &mut out.ent[gi].c);
            out.ent[gi].n = c.len();
        }
    }
}

fn n_rel(p: &PolyN, s: &S3, x: f64) -> f64 {
    let (v, sc) = p.eval(s[0], s[1], s[2], DD::from_f64(x));
    if sc.hi == 0.0 {
        0.0
    } else {
        (abs_dd(v) / sc).hi
    }
}

fn estimate(c: &[Vec<DD>; 3], kt: usize, l: f64) -> Option<Est> {
    let mut best: Option<Est> = None;
    for (f, cf) in c.iter().enumerate() {
        let v: Vec<f64> = (0..=kt).map(|k| cf[k].hi).collect();
        if let Some(mut e) = fit_radius(&v, kt, f) {
            if e.resid < 1e-3 && best.is_none_or(|b| e.resid < b.resid) {
                e.r *= l;
                best = Some(e);
            }
        }
    }
    best
}


fn done(steps: Vec<Step>, outcome: Outcome, mut loc: LocStats) -> Walk {
    loc.step = steps.len();
    Walk { steps, outcome, loc }
}

fn walk<E: Ends>(eq: &Implicit<E>, p: &PolyN, s0: S3, x0: f64, x1: f64, _g: DD, opts: &WalkOpts) -> Walk {
    let kt = opts.plan.kt;
    let mut o = MsOpts::new(kt, opts.plan.tol);
    o.plan = opts.plan;
    o.branch = Branch::Conserve;
    o.norm = StepNorm::Abs;
    o.tiny = 0.0;
    let src = Src(&eq.n);
    let mut w = Walker::<DD, _>::new(&src, x0, s0, o);
    let mut wx = Work::<DV, 1>::new(<Implicit<E> as Equations<1>>::NF, <Implicit<E> as Equations<1>>::NAUX, kt);
    let gl = [DV::splat(_g)];
    if let Some(k) = eq.skip_order {
        w.set_control(ImplicitControl::SkipOrder(k));
    }
    let dir: f64 = if x1 > x0 { 1.0 } else { -1.0 };
    let mut steps = vec![Step { x: x0, s: s0, n_rel: n_rel(p, &s0, x0), est: None }];
    let mut hist: Vec<(f64, f64)> = Vec::new();
    #[cfg_attr(not(feature = "locate_lib"), allow(unused_mut))]
    let mut loc = LocStats::default();
    #[cfg(feature = "locate_lib")]
    let mut shadow = Hist::default();
    #[cfg(not(feature = "locate_lib"))]
    let _ = Hist::default();
    while (x1 - w.x()) * dir > 0.0 {
        let x = w.x();
        if steps.len() > opts.max_steps {
            return done(steps, Outcome::StepLimit, loc);
        }
        let formed = w.form().map(|s| (s.l, [0, 1, 2].map(|f: usize| s.c[f][..=kt].to_vec())));
        let (l, cs) = match formed {
            Ok(v) => v,
            Err(Stop::ZeroPivot | Stop::NonFinite) => return done(steps, Outcome::NonFinite { x }, loc),
            Err(e) => unreachable!("{e:?}"),
        };
        if cs.iter().any(|c| c.iter().any(|v| !(v.hi.is_finite() && v.lo.is_finite()))) {
            return done(steps, Outcome::NonFinite { x }, loc);
        }
        // walk.rs's series in x: it sets the step and ends the walk where x leaves the f64 range
        let x_range = cfg!(not(feature = "locate_lib"));
        let h = if x_range {
            let sn = w.y();
            for (f, sf) in sn.iter().enumerate() {
                wx.c[f][0] = Fl::splat(*sf);
            }
            eq.taylor_coeffs(x, &gl, &mut wx);
            if wx.c.iter().any(|cf| cf[..=kt].iter().any(|c| !all_finite(c))) {
                return done(steps, Outcome::NonFinite { x }, loc);
            }
            step_size(&wx, &opts.plan)
        } else {
            w.planned()
        };
        #[cfg(not(feature = "locate_lib"))]
        let est = estimate(&cs, kt, l);
        #[cfg(feature = "locate_lib")]
        let est = {
            let g = conical_global::loc::Gate { h, bound: opts.rstop, dir, flip: opts.flip_side, x, steps: steps.len() };
            conical_global::loc::step([&cs[0], &cs[1], &cs[2]], l, estimate(&cs, kt, l), &g, &mut loc, &mut shadow)
        };
        let ahead = |e: &Est| (e.side as f64 == dir) != opts.flip_side;
        match est {
            Some(e) if ahead(&e) => hist.push((x + dir * e.r, e.r)),
            _ => hist.clear(),
        }
        steps.last_mut().unwrap().est = est;
        if hist.len() >= 5 {
            let last5 = &hist[hist.len() - 5..];
            let (xs, r) = *last5.last().unwrap();
            if r <= opts.rstop {
                let lo = last5.iter().map(|h| h.0).fold(f64::INFINITY, f64::min);
                let hi = last5.iter().map(|h| h.0).fold(f64::NEG_INFINITY, f64::max);
                return done(steps, Outcome::Singular { xstar: xs, bar: hi - lo, est: est.unwrap(), x_last: x }, loc);
            }
        }
        if !(h.is_finite() && h > 0.0) {
            return done(steps, Outcome::NonFinite { x }, loc);
        }
        match w.advance(h, x1) {
            Ok(_) => {}
            Err(Stop::NonFinite | Stop::Tiny) => return done(steps, Outcome::NonFinite { x }, loc),
            Err(e) => unreachable!("{e:?}"),
        }
        let (xn, sn) = (w.x(), w.y());
        steps.push(Step { x: xn, s: sn, n_rel: n_rel(p, &sn, xn), est: None });
    }
    done(steps, Outcome::End, loc)
}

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

fn opts(rstop: f64) -> WalkOpts {
    let mut o = WalkOpts::standard();
    o.rstop = rstop;
    o
}

fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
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
                let w = walk(&peq, &poly, s, x0d.hi, x1, DD::ZERO, &WalkOpts::standard());
                out.case(format!("blowup {name} dir={dir} d={}", d.hi), &w);
            }
        }
    }
    // the planted walks of `conical_global plant walk`
    let (alpha, a, bb) = (planted::dd(7.0, 10.0), planted::dd(13.0, 10.0), planted::dd(2.0, 5.0));
    for cubic in [false, true] {
        let poly = if cubic { planted::cubic_poly(alpha) } else { planted::linear_poly(alpha) };
        let peq = Implicit { n: poly.clone(), ends: NoEnds, skip_order: None };
        let mut o = WalkOpts::standard();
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
