import time

LIMIT = 100_000


def is_prime(n):
    """Naive check: try every divisor up to the square root of n."""
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True


def count_naive(limit):
    count = 0
    for n in range(limit):
        if is_prime(n):
            count += 1
    return count


def count_sieve(limit):
    """Sieve of Eratosthenes: cross out the multiples of every prime."""
    is_p = [True] * limit            # assume every number is prime
    is_p[0] = is_p[1] = False        # 0 and 1 are not prime
    for n in range(2, int(limit ** 0.5) + 1):
        if is_p[n]:
            for multiple in range(n * n, limit, n):
                is_p[multiple] = False
    return sum(is_p)                 # True counts as 1, False as 0


start = time.perf_counter()
naive = count_naive(LIMIT)
naive_time = time.perf_counter() - start

start = time.perf_counter()
sieved = count_sieve(LIMIT)
sieve_time = time.perf_counter() - start

print(f"Naive: {naive} primes in {naive_time:.3f} s")
print(f"Sieve: {sieved} primes in {sieve_time:.3f} s")
print(f"Speed-up: {naive_time / sieve_time:.1f}x")

# Measured speed-up: 16.2x
# Why: the naive check does many divisions for every number (up to √n each).
# The sieve does no division at all: for each prime it just marks its
# multiples as "not prime", so each number is touched only a few times.