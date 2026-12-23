"""Generate 8x8 S-boxes from a chaotic logistic map and measure their strength.

A study tool: these S-boxes are not meant to protect real data.
"""
import argparse


def logistic_sbox(x0=0.3141, r=3.99, burn=1000):
    """Return a permutation of 0..255 driven by the logistic map x -> r*x*(1-x)."""
    if not 0 < x0 < 1 or not 3.57 < r <= 4:
        raise ValueError("need 0 < x0 < 1 and 3.57 < r <= 4")
    x = x0
    for _ in range(burn):
        x = r * x * (1 - x)
    keys = []
    for value in range(256):
        x = r * x * (1 - x)
        keys.append((x, value))
    return [value for _, value in sorted(keys)]


def _walsh_max(bits):
    """Largest absolute Walsh-Hadamard coefficient of a truth table of 0/1 values."""
    w = [1 - 2 * b for b in bits]
    step = 1
    while step < len(w):
        for i in range(0, len(w), step * 2):
            for j in range(i, i + step):
                a, b = w[j], w[j + step]
                w[j], w[j + step] = a + b, a - b
        step *= 2
    return max(map(abs, w))


def nonlinearity(sbox):
    """Minimum nonlinearity over all 255 non-zero output masks (AES: 112)."""
    return min(
        128 - _walsh_max([bin(mask & y).count("1") & 1 for y in sbox]) // 2
        for mask in range(1, 256)
    )


def sac(sbox):
    """Strict avalanche criterion: mean chance an output bit flips (ideal 0.5)."""
    flips = sum(bin(sbox[x] ^ sbox[x ^ (1 << i)]).count("1") for x in range(256) for i in range(8))
    return flips / (256 * 8 * 8)


def differential_uniformity(sbox):
    """Largest entry of the difference distribution table (AES: 4)."""
    worst = 0
    for dx in range(1, 256):
        row = [0] * 256
        for x in range(256):
            row[sbox[x] ^ sbox[x ^ dx]] += 1
        worst = max(worst, max(row))
    return worst


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--x0", type=float, default=0.3141)
    p.add_argument("--r", type=float, default=3.99)
    args = p.parse_args()
    s = logistic_sbox(args.x0, args.r)
    for i in range(0, 256, 16):
        print(" ".join(f"{v:02x}" for v in s[i:i + 16]))
    print(f"\nnonlinearity: {nonlinearity(s)}")
    print(f"SAC: {sac(s):.4f}")
    print(f"differential uniformity: {differential_uniformity(s)}")


if __name__ == "__main__":
    main()
