import os
from math import gcd

# Primes below 1000, grouped into primorial chunks whose product stays
# under 2**256 so one C-level gcd per chunk strips every small factor.
def _chunks():
    sieve = bytearray(b"\x01") * 1000
    sieve[0:2] = b"\x00\x00"
    for i in range(2, 32):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * len(sieve[i * i :: i])
    chunks = []
    prod = 1
    group = []
    for p in range(2, 1000):
        if sieve[p]:
            if prod.bit_length() + p.bit_length() > 256:
                chunks.append((prod, group))
                prod = 1
                group = []
            prod *= p
            group.append(p)
    chunks.append((prod, group))
    return chunks

CHUNKS = _chunks()
# Deterministic Miller-Rabin bases for n < 2**64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)

def is_prime(n):
    # Caller guarantees no prime factor below 1000 remains.
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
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
    # Pollard-Brent: batched gcd every 256 steps, deterministic seeds.
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                step = r - k
                if step > 256:
                    step = 256
                for _ in range(step):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 256
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1

def factor(n, out):
    for prod, group in CHUNKS:
        if n == 1:
            return
        g = gcd(n, prod)
        if g > 1:
            for p in group:
                while n % p == 0:
                    out.append(p)
                    n //= p
                if n == 1:
                    return
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            out.append(m)
        else:
            d = brent(m)
            stack.append(d)
            stack.append(m // d)

def solve():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(in_dir + "/" + name, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    lines = []
    for x in nums[1 : 1 + nums[0]]:
        out = []
        factor(x, out)
        out.sort()
        lines.append(" ".join(map(str, out)))
    os.makedirs(out_dir, exist_ok=True)
    with open(out_dir + "/" + name.rsplit(".", 1)[0] + ".out", "w") as f:
        f.write("\n".join(lines) + "\n")

solve()
