//! Direct occupation basis test. Each base-4 digit is empty, singly
//! occupied in one of two ways, or paired. Pair hopping has even parity.
mod connection;
mod geometry;
mod matter;
mod pair;
fn main() {
    matter::loop_laws();
    matter::modes();
    geometry::clifford();
    geometry::spin_two();
    connection::check();
    pair::check_levels();
    pair::check_stationarity();
    let (mut ground, mut first) = ([0i32; 256], [0i32; 256]);
    let mut min_even = i32::MAX;
    let mut min_odd = i32::MAX;
    for a in 0usize..256 {
        let digit = |j: usize| (a >> (2 * j)) & 3;
        let pairs = (0..4).filter(|&j| digit(j) == 3).count();
        let particles = a.count_ones() as i32;
        let blocked = particles - 2 * pairs as i32;
        // Row sum of 2H is the lowest eigenvalue in the connected
        // block by the constant-vector eigenstate and the row bound.
        let mut rowsum = particles;
        for j in 0..4 {
            if digit(j) != 3 {
                continue;
            }
            for k in 0..4 {
                if j == k || digit(k) == 0 {
                    rowsum -= 2;
                }
            }
        }
        if blocked == 0 && pairs == 2 {
            ground[a] = 1;
            assert_eq!(rowsum, -8);
        }
        if blocked == 0 && (pairs == 1 || pairs == 3) {
            first[a] = 1;
            assert_eq!(rowsum, -6);
        }
        if particles % 2 == 0 {
            min_even = min_even.min(rowsum);
        } else {
            min_odd = min_odd.min(rowsum);
        }
    }
    assert_eq!((min_even, min_odd), (-8, -3));
    assert_eq!(
        (ground.iter().sum::<i32>(), first.iter().sum::<i32>()),
        (6, 8)
    );
    // Density and pairing stationarity at G=4, xi=1/2, multiplied by 16.
    let n = 0.75_f64;
    let gap = 2.0 * (n * (2.0 - n)).sqrt();
    assert!((gap.hypot(0.5) - 2.0).abs() < 1e-12);
    assert_eq!(0.5 * n - n * (2.0 - n), -9.0 / 16.0);
    println!(
        "R5 even minimum -4, odd minimum -1.5, adjacent pair levels -3, saddle gap parameter {gap}"
    );
}
