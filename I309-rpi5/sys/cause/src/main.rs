//! cause: which of walk.rs's exits ends each of the 22 walks that differ under the plain move (#309). `walk.rs` here is
//! the crate's own, copied, with a print at each `NonFinite` exit (`walk.diff`). Each line repeats walkdump's steps and
//! last_x, so the copy can be checked against the baseline.
mod poly {
    pub use conical_global::poly::*;
}
#[allow(dead_code)]
mod walk;
use conical_global::model::{conical, Mutation};
use conical_global::scan::start_state;
use multishoot::DD;
use walk::{walk, Outcome, WalkOpts, S3};

fn show(name: String, w: &walk::Walk) {
    let o = match w.outcome {
        Outcome::End => "end",
        Outcome::Singular { .. } => "singular",
        Outcome::StepLimit => "steplimit",
        Outcome::NonFinite { .. } => "nonfinite",
    };
    eprintln!("{name} steps={} last_x={:e} outcome={o}", w.steps.len(), w.last().x);
}

fn main() {
    let m = Mutation::default();
    let eq = conical(m);
    let forward: [(f64, &[(f64, f64)]); 5] = [
        (1.5, &[(-0.1, -200.0), (-0.01, -200.0), (0.01, 200.0), (0.1, 200.0)]),
        (2.0, &[(-0.1, -200.0), (-0.01, -200.0), (0.01, 200.0), (0.1, 200.0)]),
        (3.0, &[(-0.1, -200.0), (-0.01, -200.0), (0.01, 200.0), (0.1, 200.0)]),
        (5.0, &[(-0.01, -200.0), (0.01, 200.0)]),
        (-2.0, &[(-0.1, 200.0), (-0.01, 200.0), (0.01, -200.0), (0.1, -200.0)]),
    ];
    let opts = || {
        let mut o = WalkOpts::standard();
        o.rstop = 1e-8;
        o
    };
    let o = opts();
    for (f, walks) in forward {
        for &(f1, to) in walks {
            let (fd, f1d) = (DD::from_f64(f), DD::from_f64(f1));
            let s0: S3 = [fd, f1d, -(f1d * f1d) / fd];
            show(format!("forward f={f} f1={f1} to={to}"), &walk(&eq, &eq.n, s0, 0.0, to, fd, &o));
        }
    }
    for (tag, fi, c) in [("a", 1.0, 0.0), ("b", 2.0, 3000.0), ("c", -2.0, -3000.0)] {
        let mut o = opts();
        o.flip_side = true;
        let s0 = start_state(fi, DD::from_f64(c), &m);
        show(format!("flip_side {tag} fi={fi} c={c}"), &walk(&eq, &eq.n, s0, 200.0, -200.0, DD::from_f64(fi), &o));
    }
    let mm = Mutation::from_name("n-drift").unwrap();
    let meq = conical(mm);
    show("n-drift a fi=1 c=0".into(), &walk(&meq, &meq.n, start_state(1.0, DD::ZERO, &mm), 200.0, -200.0, DD::from_f64(1.0), &o));
}
