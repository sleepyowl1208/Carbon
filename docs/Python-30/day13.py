"""Day 13 • Closures and decorators

Given integers return zero-argument functions that each remember one integer.
Review question — Why might every function return 3?
Extension — Wrap a tool with a timer using wraps, *args and **kwargs. Record duration even on failure.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = [1,2,3]
    expected = [1,2,3]
    actual = [fn() for fn in solve(sample)]
    assert actual == expected, (actual, expected)
    print("Sample passed. Add your own edge cases.")
