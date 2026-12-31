"""Day 22 • HTTP and retries

Given simulated HTTP codes, return how many attempts are made. Retry only 429 and 503 up to three total attempts.
Review question — What if a timed-out write actually succeeded?
Extension — Build an injected transport with fake sleep. Test 400, exhaustion and success. Discuss idempotency.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = [503,429,200,200]
    expected = 3
    actual = solve(sample)
    assert actual == expected, (actual, expected)
    print("Sample passed. Add your own edge cases.")
