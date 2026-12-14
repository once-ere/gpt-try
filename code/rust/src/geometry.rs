//! Chiral Dirac matrices via Gaussian integers. Check spin-two rank over
//! GF(101), mapping i to 10. This certifies a nonzero minor; rational
//! and complex upper bounds require the separate exact Wolfram calculation.
use std::ops::{Add, Mul, Neg, Sub};
#[derive(Clone, Copy, Debug, PartialEq)]
struct Z(i64, i64);
const O: Z = Z(0, 0);
const U: Z = Z(1, 0);
const I: Z = Z(0, 1);
impl Add for Z {
    type Output = Self;
    fn add(self, b: Self) -> Self {
        Z(self.0 + b.0, self.1 + b.1)
    }
}
impl Neg for Z {
    type Output = Self;
    fn neg(self) -> Self {
        Z(-self.0, -self.1)
    }
}
impl Sub for Z {
    type Output = Self;
    fn sub(self, b: Self) -> Self {
        self + (-b)
    }
}
impl Mul for Z {
    type Output = Self;
    fn mul(self, b: Self) -> Self {
        Z(self.0 * b.0 - self.1 * b.1, self.0 * b.1 + self.1 * b.0)
    }
}
#[derive(Clone, Copy, Debug, PartialEq)]
struct Mat([[Z; 4]; 4]);
const ZERO: Mat = Mat([[O; 4]; 4]);
const SG: [i64; 4] = [1, -1, -1, -1];
fn array<F: Fn(usize, usize) -> Z>(f: F) -> Mat {
    Mat(std::array::from_fn(|i| std::array::from_fn(|j| f(i, j))))
}
fn diag(x: [i64; 4]) -> Mat {
    array(|i, j| if i == j { Z(x[i], 0) } else { O })
}
impl Add for Mat {
    type Output = Self;
    fn add(self, b: Self) -> Self {
        array(|i, j| self.0[i][j] + b.0[i][j])
    }
}
impl Sub for Mat {
    type Output = Self;
    fn sub(self, b: Self) -> Self {
        array(|i, j| self.0[i][j] - b.0[i][j])
    }
}
impl Mul for Mat {
    type Output = Self;
    fn mul(self, b: Self) -> Self {
        array(|i, j| (0..4).fold(O, |z, k| z + self.0[i][k] * b.0[k][j]))
    }
}
impl Mul<i64> for Mat {
    type Output = Self;
    fn mul(self, b: i64) -> Self {
        array(|i, j| self.0[i][j] * Z(b, 0))
    }
}
fn gamma(a: usize) -> Mat {
    let p = [
        [[U, O], [O, U]],
        [[O, U], [U, O]],
        [[O, -I], [I, O]],
        [[U, O], [O, -U]],
    ];
    array(|i, j| {
        if i / 2 == j / 2 {
            O
        } else {
            p[a][i % 2][j % 2] * Z(if i < 2 { 1 } else { SG[a] }, 0)
        }
    })
}
fn comm(a: Mat, b: Mat) -> Mat {
    a * b - b * a
}
fn biv(a: usize, b: usize) -> Mat {
    if a == b {
        ZERO
    } else {
        gamma(a) * gamma(b)
    }
}
fn trace(m: Mat) -> Z {
    (0..4).fold(O, |t, i| t + m.0[i][i])
}
pub fn clifford() {
    let id = diag([1; 4]);
    // 2*S for the prescribed boost. The transformed density coefficient
    // for the first component is 1/4 after restoring the scale.
    let boost = diag([1, 4, 4, 1]);
    assert_eq!(boost * gamma(0) * boost, gamma(0) * 4);
    assert_eq!((boost * boost).0[0][0], U);
    for i in 0..4 {
        for j in 0..4 {
            let ab = biv(i, j);
            assert_eq!(
                gamma(i) * gamma(j) + gamma(j) * gamma(i),
                id * if i == j { 2 * SG[i] } else { 0 }
            );
            for k in 0..4 {
                let x = if j == k { gamma(i) * (2 * SG[j]) } else { ZERO };
                let y = if i == k { gamma(j) * (2 * SG[i]) } else { ZERO };
                assert_eq!(comm(ab, gamma(k)), x - y);
                for l in 0..4 {
                    let m = trace(biv(k, l) * ab * (SG[k] * SG[l]));
                    assert_eq!(
                        m,
                        Z(
                            4 * (i64::from(i == l && j == k) - i64::from(i == k && j == l)),
                            0
                        )
                    );
                }
            }
            if i < j {
                let old = biv(1, 3);
                let derivative = gamma(0) * ab;
                let corrected = derivative - gamma(0) * (old + ab) + gamma(0) * old;
                let printed = derivative - gamma(0) * (old - ab) + gamma(0) * old;
                assert_eq!(corrected, ZERO);
                assert_eq!(printed, derivative * 2);
            }
        }
    }
    // a=t^2 at t=1. N=1+x^2 at x=1. Double all static coefficients.
    let mut flrw = ZERO;
    let mut f = ZERO;
    for i in 1..4 {
        flrw = flrw + gamma(i) * biv(0, i);
        f = f + biv(0, i) * biv(0, i);
        for j in i + 1..4 {
            f = f + biv(i, j) * comm(biv(0, i), biv(0, j));
        }
    }
    assert_eq!(flrw, gamma(0) * 3);
    assert_eq!(f, id * 9);
    assert_eq!(gamma(0) * biv(0, 1), gamma(1));
    assert_eq!(biv(0, 1) * biv(0, 1) * (-1), id * (-1));
    println!("R9 explicit 4x4 Clifford, boost, local connection, FLRW and static transport PASS");
}
fn rank(mut a: Vec<[i64; 20]>) -> usize {
    let mut n = 0;
    for col in 0..20 {
        if let Some(j) = (n..a.len()).find(|&j| a[j][col].rem_euclid(101) != 0) {
            a.swap(n, j);
            let pivot = a[n];
            for row in a.iter_mut().skip(n + 1) {
                let factor = row[col];
                for k in col..20 {
                    row[k] = (row[k] * pivot[col] - factor * pivot[k]).rem_euclid(101);
                }
            }
            n += 1;
        }
    }
    n
}
fn lift(z: Z) -> i64 {
    (z.0 + 10 * z.1).rem_euclid(101)
}
pub fn spin_two() {
    let e = Mat([[O, U, O, O], [-U, O, O, O], [O, O, O, -U], [O, O, U, O]]);
    let p = |a: usize, b: usize| e * biv(a, b) * (SG[a] * SG[b]);
    let tensor = |a, b, c, d| {
        let x = p(a, b);
        let y = p(c, d);
        let mut t = [0; 5];
        for n in 0usize..16 {
            t[n.count_ones() as usize] +=
                lift(x.0[n & 1][(n >> 1) & 1] * y.0[(n >> 2) & 1][n >> 3]);
        }
        t
    };
    let mut slash = Vec::new();
    let mut div = Vec::new();
    let mut curl = Vec::new();
    for i in 2..4 {
        for r in 0..4 {
            let mut row = [0; 20];
            for a in 0..4 {
                for b in 0..2 {
                    row[5 * a + r + b] = lift(gamma(a).0[i][b]);
                }
            }
            slash.push(row);
        }
    }
    for c in 0..4 {
        for d in 0..4 {
            for b in 0..4 {
                let mut row = [0; 20];
                for a in 0..4 {
                    for (k, v) in tensor(a, b, c, d).iter().enumerate() {
                        row[5 * a + k] += v * SG[a];
                    }
                }
                div.push(row);
            }
            for triple in [[0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3]] {
                let mut row = [0; 20];
                for j in 0..3 {
                    let a = triple[j];
                    let b = triple[(j + 1) % 3];
                    let h = triple[(j + 2) % 3];
                    for (k, v) in tensor(b, h, c, d).iter().enumerate() {
                        row[5 * a + k] += v;
                    }
                }
                curl.push(row);
            }
        }
    }
    for rows in [&slash, &div, &curl] {
        assert_eq!(rank(rows.clone()), 8);
    }
    assert_eq!(rank([slash, div, curl].concat()), 8);
    println!("R10 spin-two ranks modulo 101: 8 8 8 stacked 8");
}
#[test]
fn matrix_identities() {
    clifford();
}
#[test]
fn spin_two_minors() {
    spin_two();
}
