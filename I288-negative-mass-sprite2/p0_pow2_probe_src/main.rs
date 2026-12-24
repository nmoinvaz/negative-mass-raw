use multishoot::multidouble::dd::pow2i;
fn pow2_old(e: i32) -> f64 { f64::from_bits(((1023 + e) as u64) << 52) }
fn exact(e: i32) -> f64 {
    let mut p = 1.0f64;
    if e >= 0 { for _ in 0..e { p *= 2.0; } } else { for _ in 0..(-e) { p *= 0.5; } }
    p
}
fn main() {
    let (mut new_bad, mut old_bad_in, mut old_bad_out) = (vec![], vec![], vec![]);
    for e in -1074..=1023 {
        let x = exact(e);
        if pow2i(e).to_bits() != x.to_bits() { new_bad.push(e); }
        if pow2_old(e).to_bits() != x.to_bits() {
            if e >= -1022 { old_bad_in.push(e) } else { old_bad_out.push(e) }
        }
    }
    println!("pow2i differs from the exact power at {} of 2098 exponents", new_bad.len());
    println!("pow2_old differs at {} exponents in -1022..=1023 (the table's arguments are 64 and -1000..=1000)", old_bad_in.len());
    println!("pow2_old differs at {} of the 52 exponents -1074..=-1023, first {:?}", old_bad_out.len(), old_bad_out.first());
    let ok = new_bad.is_empty() && old_bad_in.is_empty() && old_bad_out.len() == 52;
    println!("P0: {}", if ok { "as expected" } else { "NOT as expected" });
    std::process::exit(if ok { 0 } else { 1 });
}
