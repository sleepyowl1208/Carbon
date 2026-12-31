"""Day 28 • Mock 4 • incident

Return IDs of started requests without any finish event in first-start order. IDs are unique per request.
Review question — Can missing logs prove a timeout?
Extension — Investigate a hanging tutor. Reproduce with a slow fake, add a deadline and regression test. Explain impact in 60 seconds.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = [('a','start'),('b','start'),('b','finish')]
    expected = ['a']
    actual = solve(sample)
    assert actual == expected, (actual, expected)
    print("Sample passed. Add your own edge cases.")
