// ---------------------------------------------------------------- throwaway: CapUnscaled's predicate from the plain tables
fn ilog2_f(x: f64) -> i32 {
    x.log2().floor() as i32
}

fn fire_cells<T: Lane>() {
    for case in cases().iter().filter(|c| c.lanes.contains(&T::NAME)) {
        let tab = build::<T>(case, 4, Ctl::None);
        let dir = if case.xb > case.xa { 1.0 } else { -1.0 };
        let mut hits = vec![];
        let mut neg = 0;
        for i in 0..tab.steps() {
            let (s, _) = tab.bounds(i);
            let valid = case.src().valid_to(s, dir);
            let stop = if (valid - case.xb) * dir < 0.0 { valid } else { case.xb };
            let limit = (stop - s).abs().min(case.hmax);
            let q = if i == 0 { ilog2_f(limit) } else { ilog2_f(tab.width(i - 1)) };
            if q < 0 {
                neg += 1;
            }
            let w = tab.width(i);
            if q < 0 && w > limit * 2f64.powi(q) / 0.3 {
                hits.push((i, q));
            }
        }
        println!(
            "FIRE {} {}: steps {}, q<0 steps {}, CapUnscaled predicate holds at {} steps {:?}",
            case.name,
            T::NAME,
            tab.steps(),
            neg,
            hits.len(),
            &hits[..hits.len().min(6)]
        );
    }
}

#[test]
fn fire_sets() {
    fire_cells::<f64>();
    fire_cells::<DD>();
    fire_cells::<QD>();
}
