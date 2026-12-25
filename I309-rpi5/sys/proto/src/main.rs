//! proto: a look ahead for #309's design, not the change. walk.rs's loop on multishoot's Walker, outside the crate, on the
//! conical equation's inward walks of #167's grid. Each case prints walkdump's line (same hash over the same bits), so
//! `diff` against walkdump's output of the same feature set shows which walks differ. `proto FI C` prints that walk's steps.
use conical_global::json;
use conical_global::model::{conical_poly, Mutation};
use conical_global::poly::{abs_dd, PolyN};
use conical_global::scan::start_state;
use conical_global::walk::{fit_radius, Est, Hist, LocStats};
use multishoot::implicit::{taylor_shift, Branch, Coefficients, Jets, Mono, StepNorm, Stop, WalkOpts, Walker};
use multishoot::DD;

const FIS: [f64; 11] = [0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 4.0, -0.5, -1.0, -2.0];
const CS: [f64; 17] = [-3000.0, -1000.0, -300.0, -100.0, -30.0, -10.0, -3.0, -1.0, 0.0, 1.0, 3.0, 10.0, 30.0, 100.0, 300.0, 1000.0, 3000.0];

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

fn n_rel(p: &PolyN, s: &[DD; 3], x: f64) -> f64 {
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

fn b(x: f64) -> String {
    format!("{:016x}", x.to_bits())
}

fn est(e: &Est) -> String {
    format!("{} {} {} {} {}", b(e.r), b(e.gamma), b(e.resid), e.field, e.side)
}

struct St {
    x: f64,
    s: [DD; 3],
    n_rel: f64,
    est: Option<Est>,
    l: f64,
    h: f64,
    norm: f64,
}

fn walk(p: &PolyN, s0: [DD; 3], x0: f64, x1: f64, rstop: f64) -> (Vec<St>, String, LocStats) {
    let kt = 30;
    let mut o = WalkOpts::new(kt, 1e-32);
    o.plan.hmax = 10.0;
    o.branch = Branch::Conserve;
    o.norm = StepNorm::Abs;
    o.tiny = 0.0;
    let src = Src(p);
    let mut w = Walker::<DD, _>::new(&src, x0, s0, o);
    let dir: f64 = if x1 > x0 { 1.0 } else { -1.0 };
    let mut steps = vec![St { x: x0, s: s0, n_rel: n_rel(p, &s0, x0), est: None, l: 0.0, h: 0.0, norm: 0.0 }];
    let mut hist: Vec<(f64, f64)> = Vec::new();
    #[cfg_attr(not(feature = "locate_lib"), allow(unused_mut))]
    let mut loc = LocStats::default();
    #[cfg(feature = "locate_lib")]
    let mut shadow = Hist::default();
    #[cfg(not(feature = "locate_lib"))]
    let _ = Hist::default();
    let outcome = loop {
        let x = w.x();
        if !((x1 - x) * dir > 0.0) {
            break "end".to_string();
        }
        if steps.len() > 4000 {
            break "steplimit".to_string();
        }
        let formed = w.form().map(|s| {
            let cf: [Vec<DD>; 3] = [0, 1, 2].map(|f| (0..=kt).map(|k| s.c[f][k]).collect());
            (s.l, cf)
        });
        let (l, cs) = match formed {
            Ok(v) => v,
            Err(Stop::ZeroPivot | Stop::NonFinite) => break format!("nonfinite {}", b(x)),
            Err(e) => unreachable!("{e:?}"),
        };
        if cs.iter().any(|c| c.iter().any(|v| !(v.hi.is_finite() && v.lo.is_finite()))) {
            break format!("nonfinite {}", b(x));
        }
        let norm = (kt - 1..=kt).flat_map(|k| cs.iter().map(move |c| c[k].hi.abs())).fold(0.0, f64::max);
        let e = estimate(&cs, kt, l);
        #[cfg(feature = "locate_lib")]
        let e = {
            let gt = conical_global::loc::Gate { h: w.planned(), bound: rstop, dir, flip: false, x, steps: steps.len() };
            conical_global::loc::step([&cs[0], &cs[1], &cs[2]], l, e, &gt, &mut loc, &mut shadow)
        };
        match e {
            Some(e) if e.side as f64 == dir => hist.push((x + dir * e.r, e.r)),
            _ => hist.clear(),
        }
        let last = steps.last_mut().unwrap();
        last.est = e;
        last.l = l;
        last.norm = norm;
        last.h = w.planned();
        if hist.len() >= 5 {
            let last5 = &hist[hist.len() - 5..];
            let (xs, r) = *last5.last().unwrap();
            if r <= rstop {
                let lo = last5.iter().map(|h| h.0).fold(f64::INFINITY, f64::min);
                let hi = last5.iter().map(|h| h.0).fold(f64::NEG_INFINITY, f64::max);
                break format!("singular {} {} {} {}", b(xs), b(hi - lo), est(&e.unwrap()), b(x));
            }
        }
        let h = w.planned();
        if !(h.is_finite() && h > 0.0) {
            break format!("nonfinite {}", b(x));
        }
        match w.advance(h, x1) {
            Ok(_) => {}
            Err(Stop::NonFinite | Stop::Tiny) => break format!("nonfinite {}", b(x)),
            Err(e) => unreachable!("{e:?}"),
        }
        let (xn, sn) = (w.x(), w.y());
        steps.push(St { x: xn, s: sn, n_rel: n_rel(p, &sn, xn), est: None, l: 0.0, h: 0.0, norm: 0.0 });
    };
    loc.step = steps.len();
    (steps, outcome, loc)
}

fn fnv(h: &mut u64, s: &str) {
    for c in s.bytes() {
        *h = (*h ^ c as u64).wrapping_mul(0x0000_0100_0000_01b3);
    }
}

fn main() {
    let a: Vec<f64> = std::env::args().skip(1).map(|v| v.parse().unwrap()).collect();
    let m = Mutation::default();
    let p = conical_poly(&m);
    for &fi in &FIS {
        for &c in &CS {
            if a.len() == 2 && (fi, c) != (a[0], a[1]) {
                continue;
            }
            let s0 = start_state(fi, DD::from_f64(c), &m);
            let (steps, outcome, loc) = walk(&p, s0, 200.0, -200.0, 1e-8);
            let mut h = 0xcbf2_9ce4_8422_2325u64;
            for (i, s) in steps.iter().enumerate() {
                let st: Vec<String> = s.s.iter().map(|v| format!("{} {}", b(v.hi), b(v.lo))).collect();
                let line = format!("{} {} {} {}", b(s.x), st.join(" "), b(s.n_rel), s.est.as_ref().map(est).unwrap_or_else(|| "-".into()));
                fnv(&mut h, &line);
                fnv(&mut h, "\n");
                if a.len() == 2 {
                    let es = s.est.map(|e| format!("R={:.3e} side={} field={} resid={:.1e}", e.r, e.side, e.field, e.resid)).unwrap_or_else(|| "-".into());
                    println!("  {i} x={:.17e} l={:e} h={:.3e} norm_s={:.3e} F={:.3e} {es}", s.x, s.l, s.h, s.norm, s.s[0].hi);
                }
            }
            fnv(&mut h, &outcome);
            println!(
                "inward fi={fi} c={c} steps={} hash={h:016x} last_x={:e} outcome={outcome} loc={}",
                steps.len(),
                steps.last().unwrap().x,
                json::loc(&loc)
            );
        }
    }
}
