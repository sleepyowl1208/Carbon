"""Day 09 • Type hints and validation

Return a positive integer limit from a dict or 5 if absent or invalid. Exclude bool.
Review question — Will a type hint reject bad runtime input?
Extension — Type the parser. Test a numeric string. Explain missing versus invalid configuration.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = {'limit':0}
    expected = 5
    actual = solve(sample)
    assert actual == expected, (actual, expected)
    print("Sample passed. Add your own edge cases.")
