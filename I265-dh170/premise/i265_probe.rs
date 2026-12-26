//! I265 premise probe (not committed): PG through the table in f64, dd and qd, and the source's own output at the failing x.
use multishoot::multidouble::dd::DD;
use multishoot::multidouble::qd::QD;
use multishoot::plane::Real;
use multishoot::table::{Error, Opts, SeriesSource, Table};
use std::cell::Cell;

trait Lane: Real {
    const NAME: &'static str;
    const NB: usize;
    const TAIL: f64;
    fn parts(self) -> Vec<f64>;
}
impl Lane for f64 {
    const NAME: &'static str = "f64";
    const NB: usize = 20;
    const TAIL: f64 = 1e-13;
    fn parts(self) -> Vec<f64> {
        vec![self]
    }
}
impl Lane for DD {
    const NAME: &'static str = "dd";
    const NB: usize = 30;
    const TAIL: f64 = 1e-25;
    fn parts(self) -> Vec<f64> {
        vec![self.hi, self.lo]
    }
}
impl Lane for QD {
    const NAME: &'static str = "qd";
    const NB: usize = 60;
    const TAIL: f64 = 1e-55;
    fn parts(self) -> Vec<f64> {
        self.x.to_vec()
    }
}

struct Pole {
    calls: Cell<usize>,
}

fn pole_series<T: Lane>(x0: f64, out: &mut [T]) {
    let d = T::from_f64(x0) - T::from_f64(5.0);
    out[0] = d.recip();
    for k in 0..out.len() - 1 {
        out[k + 1] = -out[k] / d;
    }
}

impl<T: Lane> SeriesSource<T> for Pole {
    fn functions(&self) -> usize {
        1
    }
    fn series(&self, x0: f64, dir: f64, nb: usize, out: &mut [T]) -> f64 {
        self.calls.set(self.calls.get() + 1);
        pole_series(x0, &mut out[..nb]);
        dir * f64::INFINITY
    }
}

/// the first order whose high part is not finite, the first whose high part is finite and another part is not, and the
/// largest finite order's log10 |c|
fn inspect<T: Lane>(x0: f64) -> (Option<usize>, Option<usize>, f64) {
    let mut c = vec![T::zero(); T::NB];
    pole_series(x0, &mut c);
    let mut first_hi = None;
    let mut first_low = None;
    let mut top = f64::NEG_INFINITY;
    for (k, v) in c.iter().enumerate() {
        let p = v.parts();
        if !p[0].is_finite() {
            first_hi.get_or_insert(k);
        } else {
            top = top.max(p[0].abs().log10());
            if p.iter().any(|x| !x.is_finite()) {
                first_low.get_or_insert(k);
            }
        }
    }
    (first_hi, first_low, top)
}

fn go<T: Lane>() {
    let d_ovf = f64::MAX.powf(-1.0 / T::NB as f64);
    let src = Pole { calls: Cell::new(0) };
    let r = Table::<T>::build(&src, 0.0, 10.0, &Opts::new(T::NB, T::TAIL));
    let calls = src.calls.get();
    match r {
        Err(Error::Stall { x }) => {
            println!(
                "PG {}: Stall at x = {x:.17}, 5 - x = {:.4e}, steps {} (source calls {calls}); f64::MAX^(-1/nb) = {d_ovf:.4e}",
                T::NAME,
                5.0 - x,
                calls - 1
            );
            let (a, b, t) = inspect::<T>(x);
            println!("   source at that x: first non-finite order {a:?}, first partly non-finite {b:?}, top finite log10|c| {t:.2}");
        }
        Err(Error::NotFinite { x, f, k }) => {
            println!(
                "PG {}: NotFinite f {f} k {k} at x = {x:.17}, 5 - x = {:.4e}, steps before {} (source calls {calls}); f64::MAX^(-1/nb) = {d_ovf:.4e}, ratio {:.3}",
                T::NAME,
                5.0 - x,
                calls - 1,
                (5.0 - x) / d_ovf
            );
            let (a, b, t) = inspect::<T>(x);
            println!("   source alone at that x: first non-finite order {a:?} (nb - 1 = {}), first partly non-finite {b:?}, top finite log10|c| {t:.2}", T::NB - 1);
        }
        Err(e) => println!("PG {}: {e:?}", T::NAME),
        Ok(t) => println!("PG {}: Ok, {} steps", T::NAME, t.steps()),
    }
    // the source alone, at distances 10^-j: where its own output stops being finite
    let mut row = String::new();
    for j in 4..=17 {
        let d = 10f64.powi(-j);
        let x = 5.0 - d;
        let (a, b, t) = inspect::<T>(x);
        row += &format!(" 1e-{j}:{}{}", a.map_or("ok".to_string(), |k| format!("inf@{k}")), if b.is_some() { "(low!)" } else { "" });
        let _ = t;
    }
    println!("   source alone by distance:{row}");
}

#[test]
fn i265_premise() {
    go::<f64>();
    go::<DD>();
    go::<QD>();
}

/// PG in the variable s = x / l (l a power of two): g(s) = f(l s), whose coefficients about s0 are c_k l^k
struct ScaledPole {
    l: f64,
    pole: f64,
}

impl<T: Lane> SeriesSource<T> for ScaledPole {
    fn functions(&self) -> usize {
        1
    }
    fn series(&self, s0: f64, dir: f64, nb: usize, out: &mut [T]) -> f64 {
        let d = T::from_f64(s0 * self.l) - T::from_f64(self.pole);
        let l = T::from_f64(self.l);
        out[0] = d.recip();
        for k in 0..nb - 1 {
            out[k + 1] = -(out[k] / d) * l;
        }
        dir * f64::INFINITY
    }
}

fn scaled_run<T: Lane>(lexp: i32, xa: f64, pole: f64, xb: f64) -> Vec<(f64, f64)> {
    let l = 2f64.powi(lexp);
    let src = ScaledPole { l, pole };
    let r = Table::<T>::build(&src, xa / l, xb / l, &Opts::new(T::NB, T::TAIL));
    match r {
        Ok(t) => {
            println!("scaled {} l=2^{lexp} xa={xa}: Ok, {} steps", T::NAME, t.steps());
            (0..t.steps()).map(|i| (t.bounds(i).0 * l, t.width(i) * l)).collect()
        }
        Err(Error::Stall { x }) => {
            println!(
                "scaled {} l=2^{lexp} xa={xa}: Stall at x = {:.17}, 5 - x = {:.4e}, source calls {}",
                T::NAME,
                x * l,
                pole - x * l,
                0
            );
            vec![]
        }
        Err(e) => {
            println!("scaled {} l=2^{lexp} xa={xa}: {e:?} (x = {:?})", T::NAME, e);
            vec![]
        }
    }
}

#[test]
fn i265_scaled_variable() {
    // the pole moved to 15: no singularity on the path; the scaled table's steps must be the plain table's / l bit for bit
    for lexp in [-40, -9, 9, 40] {
        let l = 2f64.powi(lexp);
        let plain = {
            struct P15;
            impl<U: Lane> SeriesSource<U> for P15 {
                fn functions(&self) -> usize {
                    1
                }
                fn series(&self, x0: f64, dir: f64, nb: usize, out: &mut [U]) -> f64 {
                    let d = U::from_f64(x0) - U::from_f64(15.0);
                    out[0] = d.recip();
                    for k in 0..nb - 1 {
                        out[k + 1] = -out[k] / d;
                    }
                    dir * f64::INFINITY
                }
            }
            let t = Table::<DD>::build(&P15, 0.0, 10.0, &Opts::new(DD::NB, DD::TAIL)).unwrap();
            (0..t.steps()).map(|i| (t.bounds(i), t.width(i))).collect::<Vec<_>>()
        };
        let s = {
            let src = ScaledPole { l, pole: 15.0 };
            let t = Table::<DD>::build(&src, 0.0, 10.0 / l, &Opts::new(DD::NB, DD::TAIL));
            match t {
                Ok(t) => (0..t.steps()).map(|i| (t.bounds(i), t.width(i))).collect::<Vec<_>>(),
                Err(e) => {
                    println!("pole at 15, l = 2^{lexp}: {e:?}");
                    continue;
                }
            }
        };
        let eq = plain.len() == s.len()
            && plain
                .iter()
                .zip(&s)
                .all(|(a, b)| a.0 .0 == b.0 .0 * l && a.0 .1 == b.0 .1 * l && a.1 == b.1 * l);
        println!("pole at 15, dd, l = 2^{lexp}: plain {} steps, scaled {} steps, bitwise covariant: {eq}", plain.len(), s.len());
    }
    // PG from 5 - 1e-6 with l = 2^-20: past the plain table's overflow distance
    let xa = 5.0 - 1e-6;
    scaled_run::<DD>(-20, xa, 5.0, 10.0);
    scaled_run::<QD>(-20, 5.0 - 1e-4, 5.0, 10.0);
}

/// c_k l^k by (c_{k-1} l) / d, so no intermediate passes the final coefficient's size
struct ScaledPole2 {
    l: f64,
    calls: Cell<usize>,
}

impl<T: Lane> SeriesSource<T> for ScaledPole2 {
    fn functions(&self) -> usize {
        1
    }
    fn series(&self, s0: f64, dir: f64, nb: usize, out: &mut [T]) -> f64 {
        self.calls.set(self.calls.get() + 1);
        let d = T::from_f64(s0 * self.l) - T::from_f64(5.0);
        let l = T::from_f64(self.l);
        out[0] = d.recip();
        for k in 0..nb - 1 {
            out[k + 1] = -(out[k] * l) / d;
        }
        dir * f64::INFINITY
    }
}

struct Rec {
    starts: std::cell::RefCell<Vec<f64>>,
}

impl<T: Lane> SeriesSource<T> for Rec {
    fn functions(&self) -> usize {
        1
    }
    fn series(&self, x0: f64, dir: f64, nb: usize, out: &mut [T]) -> f64 {
        self.starts.borrow_mut().push(x0);
        pole_series(x0, &mut out[..nb]);
        dir * f64::INFINITY
    }
}

fn resume<T: Lane>(lexp: i32) {
    let l = 2f64.powi(lexp);
    let rec = Rec { starts: Default::default() };
    let r = Table::<T>::build(&rec, 0.0, 10.0, &Opts::new(T::NB, T::TAIL));
    let starts = rec.starts.borrow();
    let n_plain = starts.len() - 1;
    let x_fail = *starts.last().unwrap();
    println!("{}: plain table {} steps then {:?}; resuming the scaled source (l = 2^{lexp}) at the failing start {x_fail:.17} (bits {:#018x})", T::NAME, n_plain, r.as_ref().err(), x_fail.to_bits());
    // the plain and scaled series at the resumption point: bitwise covariance where the plain one is finite
    let x_ok = starts[starts.len() - 2];
    let mut a = vec![T::zero(); T::NB];
    let mut b = vec![T::zero(); T::NB];
    pole_series(x_ok, &mut a);
    SeriesSource::<T>::series(&ScaledPole2 { l, calls: Cell::new(0) }, x_ok / l, 1.0, T::NB, &mut b);
    let mut same = 0;
    for k in 0..T::NB {
        let pa = a[k].parts();
        let pb = b[k].parts();
        let (k1, k2) = ((k / 2) as i32, (k - k / 2) as i32);
        if pa.iter().zip(&pb).all(|(u, v)| (u * l.powi(k1)) * l.powi(k2) == *v) {
            same += 1;
        }
    }
    println!("   at the last finite start {x_ok:.17}: scaled coefficients equal plain * l^k bit for bit at {same} of {} orders", T::NB);
    let src = ScaledPole2 { l, calls: Cell::new(0) };
    let r2 = Table::<T>::build(&src, x_fail / l, 10.0 / l, &Opts::new(T::NB, T::TAIL));
    match r2 {
        Err(Error::Stall { x }) => println!(
            "   scaled: Stall at x = {:.17}, 5 - x = {:.4e}; {} steps in all ({n_plain} plain + {} scaled)",
            x * l,
            5.0 - x * l,
            n_plain + src.calls.get() - 1,
            src.calls.get() - 1
        ),
        other => println!("   scaled: {:?}", other.map(|t| t.steps())),
    }
}

#[test]
fn i265_resume() {
    resume::<DD>(-40);
    resume::<QD>(-30);
}
