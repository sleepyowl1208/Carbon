"""Day 02 • Dictionary counting

Count nonblank strings after stripping and lowercasing. Ignore nonstrings.
Review question — What breaks if a key is absent?
Extension — Count tool calls by name. Add a mixed-case test.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = [' A','a',None,'B']
    expected = {'a':2,'b':1}
    actual = solve(sample)
    assert actual == expected, (actual, expected)
    print("Sample passed. Add your own edge cases.")
