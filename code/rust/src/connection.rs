//! Integer check of the contorsion field equation for kappa=4. Integer
//! arithmetic is exact because the total action is multiplied by eight.
type Tensor = [[[i64; 4]; 4]; 4];
fn permutation(v: [usize; 4]) -> i64 {
    let mut n = 1;
    for (i, x) in v.iter().enumerate() {
        for y in v.iter().take(i) {
            n *= (*x as i64 - *y as i64).signum();
        }
    }
    n
}
const SIG: [i64; 4] = [1, -1, -1, -1];
fn action(k: &Tensor, j: [i64; 4]) -> i64 {
    let mut value = 0;
    for a in 0..4 {
        for b in 0..4 {
            for c in 0..4 {
                value -=
                    SIG[a] * SIG[b] * SIG[c] * (k[a][a][c] * k[b][c][b] - k[b][a][c] * k[a][c][b]);
                for d in 0..4 {
                    value += 2 * permutation([d, a, b, c]) * SIG[d] * j[d] * k[a][b][c];
                }
            }
        }
    }
    value
}
pub fn check() {
    let mut trials = 0;
    for j in [
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1],
        [1, 2, -3, 5],
    ] {
        let mut k = [[[0; 4]; 4]; 4];
        for a in 0..4 {
            for b in 0..4 {
                for c in 0..4 {
                    k[a][b][c] = (0..4).map(|d| permutation([d, a, b, c]) * j[d]).sum();
                }
            }
        }
        let norm = (0..4).map(|d| j[d] * j[d] * SIG[d]).sum::<i64>();
        assert_eq!(action(&k, j), 6 * norm);
        for a in 0..4 {
            for b in 0..4 {
                for c in b + 1..4 {
                    let mut plus = k;
                    let mut minus = k;
                    plus[a][b][c] += 1;
                    plus[a][c][b] -= 1;
                    minus[a][b][c] -= 1;
                    minus[a][c][b] += 1;
                    assert_eq!(action(&plus, j), action(&minus, j));
                    trials += 1;
                }
            }
        }
    }
    println!("R8 stationary contorsion {trials} exact directional checks");
}
#[test]
fn all_components() {
    check();
}
