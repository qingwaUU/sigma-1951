from math import gcd, isqrt, prod
from os import environ, listdir, makedirs

sv = bytearray(b"\1") * 100
sv[0:2] = b"\0\0"
for i in range(2, 10):
    if sv[i]:
        sv[i * i:100:i] = b"\0" * len(range(i * i, 100, i))
SMALL = [i for i in range(100) if sv[i]]


def is_prime(n):
    for p in SMALL:
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def brent(n):
    for c in range(1, 1000):
        y, r, q, g = 2, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
    return n


def factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out[n] = out.get(n, 0) + 1
    elif isqrt(n) ** 2 == n:
        factor(isqrt(n), out)
        factor(isqrt(n), out)
    else:
        d = brent(n)
        factor(d, out)
        factor(n // d, out)


def sigma(x):
    n, out = x, {}
    for p in SMALL:
        if p * p > n:
            break
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    if n > 1:
        factor(n, out)
    return prod((p ** (e + 1) - 1) // (p - 1) for p, e in out.items())


def main():
    in_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = listdir(in_dir)[0]
    with open(in_dir + "/" + name) as f:
        data = list(map(int, f.read().split()))
    cache, lines = {}, []
    for x in data[1:1 + data[0]]:
        if x not in cache:
            cache[x] = sigma(x)
        lines.append(str(cache[x]))
    makedirs(out_dir, exist_ok=True)
    out_name = name.rsplit(".", 1)[0] + ".out"
    with open(out_dir + "/" + out_name, "w") as f:
        f.write("\n".join(lines) + "\n")


main()
