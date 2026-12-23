use multishoot::implicit::*;
use multishoot::multidouble::qd::QD;
use multishoot::DD;
use std::time::Instant;

struct Eq {
    pat: Vec<Mono>,
    polys: Vec<Vec<i64>>,
}
impl<T: Scalar> Coefficients<T> for Eq {
    fn pattern(&self) -> Vec<Mono> {
        self.pat.clone()
    }
    fn jets(&self, x0: f64, _kt: usize, out: &mut Jets<T>) {
        for (g, p) in self.polys.iter().enumerate() {
            let poly: Vec<T> = p.iter().map(|&c| T::from_f64(c as f64)).collect();
            taylor_shift(&poly, x0, &mut out.ent[g].c);
            out.ent[g].n = poly.len();
        }
    }
}

fn run<T: Real>(kt: usize, tol: f64, samples: usize, reps: usize) -> (f64, usize, usize) {
    // N3 = N1 (y'' - 2 y), branch K-A at x = 0: y = exp(x^2 / 2)... use y = 1, y' = 0, y'' = 1
    let q = [
        ((0, 0, 3), vec![1i64]),
        ((1, 0, 2), vec![-2]),
        ((2, 0, 1), vec![-1]),
        ((1, 1, 1), vec![0, -2]),
        ((0, 2, 1), vec![0, 0, -1]),
        ((3, 0, 0), vec![2]),
        ((2, 1, 0), vec![0, 4]),
        ((1, 2, 0), vec![0, 0, 2]),
    ];
    let eq = Eq { pat: q.iter().map(|t| t.0).collect(), polys: q.iter().map(|t| t.1.clone()).collect() };
    let mut best = f64::INFINITY;
    let (mut steps, mut cr) = (0, 0);
    for _ in 0..reps {
        let mut o = WalkOpts::new(kt, tol);
        o.plan.hmax = 0.3;
        o.step_samples = samples;
        let mut w = Walker::<T, _>::new(&eq, 0.0, [T::one(), T::zero(), T::one()], o);
        let t = Instant::now();
        let out = w.run(0.9, &[]);
        best = best.min(t.elapsed().as_secs_f64());
        steps = out.steps;
        cr = out.crossings.len();
    }
    (best, steps, cr)
}

fn main() {
    for samples in [0usize, 8, 16, 32] {
        let (a, s, c) = run::<f64>(22, 1e-14, samples, 3000);
        let (b, _, _) = run::<DD>(42, 1e-30, samples, 600);
        let (d, _, _) = run::<QD>(80, 1e-62, samples, 100);
        println!("samples {samples:2}: f64 {:.1} us/step, dd {:.1} us/step, qd {:.1} us/step ({s} steps, {c} crossings)", a / s as f64 * 1e6, b / s as f64 * 1e6, d / s as f64 * 1e6);
    }
}
