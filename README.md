# S-Box Lab

Builds 8x8 substitution boxes from a chaotic logistic map and measures how strong they are.

## Metrics
| Metric | This default S-box | AES S-box |
|---|---|---|
| Nonlinearity (higher is better) | 94 | 112 |
| Differential uniformity (lower is better) | 10 | 4 |
| SAC (ideal 0.5) | 0.5015 | about 0.50 |

This is a study tool. Do not use these S-boxes to protect real data.

## Run
```sh
python sbox.py --x0 0.3141 --r 3.99
```

## Test
```sh
python -m unittest
```
