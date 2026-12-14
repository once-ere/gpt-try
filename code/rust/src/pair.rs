//! Independent collective-spin diagonalization of the entire 256-state space.
//! Count the blocked orbitals and every allowed total pseudospin. Sturm
//! inertia counts give eigenvalues without a native eigensolver dependency.
fn choose(n: usize, k: usize) -> usize {
    if k > n {
        return 0;
    }
    (1..=k).fold(1, |v, i| v * (n + 1 - i) / i)
}
fn roots(d: &[f64], coupling2: &[f64]) -> Vec<f64> {
    if coupling2.iter().all(|v| *v == 0.0) {
        return d.to_vec();
    }
    (0..d.len())
        .map(|target| {
            let (mut lo, mut hi) = (-20.0, 20.0);
            for _ in 0..72 {
                let x = (lo + hi) / 2.;
                let (mut count, mut pivot) = (0, 1.);
                for i in 0..d.len() {
                    pivot = d[i] - x - if i > 0 { coupling2[i - 1] / pivot } else { 0. };
                    if pivot.abs() < 1e-90 {
                        pivot = -1e-90;
                    }
                    if pivot < 0. {
                        count += 1;
                    }
                }
                if count <= target {
                    lo = x;
                } else {
                    hi = x;
                }
            }
            (lo + hi) / 2.
        })
        .collect()
}
fn spectrum(source: f64) -> Vec<f64> {
    let mut out = vec![];
    for blocked in 0..=4 {
        let active = 4 - blocked;
        for r in 0..=active / 2 {
            let spin_multiplicity =
                choose(active, r) - if r == 0 { 0 } else { choose(active, r - 1) };
            let copies = choose(4, blocked) * (1 << blocked) * spin_multiplicity;
            let (mut diag, mut off) = (vec![], vec![]);
            for k in r..=active - r {
                let bb = (k - r) * (active + 1 - r - k);
                diag.push((2 * k + blocked) as f64 / 2. - bb as f64);
                if k < active - r {
                    off.push(source * source * ((active - r - k) * (k + 1 - r)) as f64);
                }
            }
            let block = roots(&diag, &off);
            for _ in 0..copies {
                out.extend_from_slice(&block);
            }
        }
    }
    out.sort_by(f64::total_cmp);
    assert_eq!(out.len(), 256);
    out
}
fn close(a: f64, b: f64) {
    assert!((a - b).abs() < 1e-11, "{a} versus {b}");
}
pub fn check_levels() {
    for h in [0., 0.5] {
        let v = spectrum(h);
        // Export sorted levels, preserving every repeated eigenvalue.
        if std::env::var_os("QG_EXPORT").is_some() {
            for (i, e) in v.iter().enumerate() {
                println!("LEVEL {h:.1} {i} {e:.17}");
            }
        }
        if h == 0. {
            let expected = [
                (-4., 1),
                (-3., 2),
                (-1.5, 16),
                (0., 29),
                (0.5, 16),
                (1., 54),
                (1.5, 96),
                (2., 42),
            ];
            let mut k = 0;
            for (level, n) in expected {
                for _ in 0..n {
                    close(v[k], level);
                    k += 1;
                }
            }
        } else {
            close(v[0], -(5. + 33_f64.sqrt()) / 2.);
            close(v[1], -(3. + 13_f64.sqrt()) / 2.);
            close(v[2], -1. - 3_f64.sqrt());
        }
        println!(
            "R6 source={h:.1} ground={:.12} first={:.12} gap={:.12}",
            v[0],
            v[1],
            v[1] - v[0]
        );
    }
    // Check every supporting line, including the odd-particle sectors.
    for j in 0..4 {
        for b in 0..=4 {
            for k in 0..=4 - b {
                let n = 2 * k + b;
                let twice = n - 2 * k * (5 - b - k);
                assert!(twice >= 2 * j * (j - 4) + (2 * j - 3) * (n - 2 * j));
            }
        }
    }
}
pub fn check_stationarity() {
    for source in [0., 0.5] {
        // Minimize the density functional by bisection of dE/dn, as
        // opposed to using the order parameter as the C code does.
        let (mut left, mut right) = (0_f64, 1_f64);
        for _ in 0..60 {
            let n = (left + right) / 2.;
            let z = (n * (2. - n)).sqrt() / 2.;
            let grad = 0.5 - (4. * z + source) * (1. - n) / (2. * z);
            if grad < 0. {
                left = n;
            } else {
                right = n;
            }
        }
        let n = (left + right) / 2.;
        let z = (n * (2. - n)).sqrt() / 2.;
        let x = source + 4. * z;
        let e = x.hypot(0.5);
        let ks = n / 2. - 4. * z * z - 2. * source * z;
        close(z, x / (2. * e));
        close(ks, (x - source).powi(2) / 4. + 0.5 - e);
        close(ks, 0.5 - e + 2. * (x - source) * z - 4. * z * z);
        println!("R7 source={source:.1} field={x:.12} pole={e:.12} potential={ks:.12} n={n:.12}");
    }
}
#[test]
fn all_levels() {
    check_levels();
}
#[test]
fn density_and_pair_fields() {
    check_stationarity();
}
