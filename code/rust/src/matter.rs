//! Multiplication by a signed basis unit is sufficient after polarization.
//! Encode its sign separately, indices 0..3 and 4..7 are quaternion halves.
#[derive(Clone, Copy, Debug, Eq, PartialEq)]
struct Unit(i32, usize);
impl Unit {
    fn mul(self, y: Self) -> Self {
        let (a, b) = (self.1 % 4, y.1 % 4);
        let (left, right) = (self.1 >= 4, y.1 >= 4);
        let (i, j) = if right { (b, a) } else { (a, b) };
        let quat = if i == 0 || j == 0 || (j + 3 - i) % 3 == 1 && i != j {
            1
        } else {
            -1
        };
        let conjugate = if left && b != 0 { -1 } else { 1 };
        let swap = if left && right { -1 } else { 1 };
        Self(self.0 * y.0 * quat * conjugate * swap, self.1 ^ y.1)
    }
    fn dot(self, t: Self) -> i32 {
        if self.1 == t.1 {
            self.0 * t.0
        } else {
            0
        }
    }
    fn bar(self) -> Self {
        Self(if self.1 == 0 { self.0 } else { -self.0 }, self.1)
    }
}
pub fn loop_laws() {
    let units = (0..8).map(|i| Unit(1, i)).collect::<Vec<_>>();
    for &a in &units {
        for &b in &units {
            for &c in &units {
                for &u in &units {
                    assert_eq!(
                        a.bar().mul(b.mul(c)).dot(u) + b.bar().mul(a.mul(c)).dot(u),
                        2 * a.dot(b) * c.dot(u)
                    );
                    assert_eq!(
                        c.mul(b).mul(a.bar()).dot(u) + c.mul(a).mul(b.bar()).dot(u),
                        2 * a.dot(b) * c.dot(u)
                    );
                }
                for &d in &units {
                    let ab = a.mul(b);
                    let cd = c.mul(d);
                    assert_eq!(ab.dot(cd) + a.mul(d).dot(c.mul(b)), 2 * a.dot(c) * b.dot(d));
                    for &v in &units {
                        let polarized = |p: Unit, q: Unit| {
                            p.mul(b).mul(c.mul(q)).dot(v) - p.mul(b.mul(c).mul(q)).dot(v)
                        };
                        assert_eq!(polarized(a, d) + polarized(d, a), 0);
                    }
                }
            }
        }
    }
    assert_eq!(units[1].mul(units[2]).mul(units[4]), Unit(1, 7));
    assert_eq!(units[1].mul(units[2].mul(units[4])), Unit(-1, 7));
    println!("R11 4096 polarized compositions and Moufang identities plus both inverse laws PASS");
}
// Canonical real scalar curvature at unit vacuum and potential parameters.
// Quadratic homogeneous part of V3, sampled on individual basis vectors.
fn potential(x: [i32; 10]) -> i32 {
    let [a, b, c, d, u, v, r, s, t, w] = x;
    4 * c * c
        + 3 * (u * u + v * v)
        + 2 * ((r * r + 2 * a * a) + (s * s + 2 * b * b))
        + 2 * ((t - 2 * c).pow(2) + (w - 2 * d).pow(2))
    // The two charged off-diagonal cross terms have a factor sqrt(2).
    // These are restored separately via their squared entries below.
}
pub fn modes() {
    let mut diagonal = [0; 10];
    for (i, entry) in diagonal.iter_mut().enumerate() {
        let mut e = [0; 10];
        e[i] = 1;
        *entry = potential(e);
    }
    assert_eq!(diagonal, [4, 4, 12, 8, 3, 3, 2, 2, 2, 2]);
    // Above diagonal entries represent twice the Hessian. Each tuple
    // gives the pair of indices and its squared off-diagonal entry.
    for (i, j, off2, tr, det) in [
        (0, 6, 8, 6, 0),
        (1, 7, 8, 6, 0),
        (2, 8, 16, 14, 8),
        (3, 9, 16, 10, 0),
    ] {
        assert_eq!(diagonal[i] + diagonal[j], tr);
        assert_eq!(diagonal[i] * diagonal[j] - off2, det);
    }
    // Symmetric tensor and doublet tangents, in squared-mass units.
    let (g, b, v, w) = (1., 0.5, 1., 1.);
    let a = (v * v + 4. * w * w) * g * g / 4.;
    let d = (v * v + 4. * w * w) * b * b;
    let mix = -(v * v + 4. * w * w) * g * b / 2.;
    assert_eq!(
        (g * g * (v * v + 2. * w * w) / 4., a + d, a * d - mix * mix),
        (0.75, 2.5, 0.)
    );
    let n = 0.75_f64;
    let rho = 2. * 0.25 * n * (2. - n) / 4.;
    let dn2 = (1. - n).powi(2) / (4. * n * (2. - n));
    for (ell, squared) in [(0., 0.), (2., 121. / 64.)] {
        let frequency = 4. * (2. + 0.5 * dn2 * ell) * rho * ell;
        assert!((frequency - squared).abs() < 1e-14);
    }
    println!("R12 gauge and scalar mass blocks, phase curvature and lattice frequencies PASS");
}
#[test]
fn polarization() {
    loop_laws();
}
#[test]
fn quadratic_modes() {
    modes();
}
