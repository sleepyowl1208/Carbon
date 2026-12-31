"""Day 07 • Mock 1 • aggregation

Total nonnegative integer token counts per model from pairs. Ignore bool and invalid counts.
Review question — Why is isinstance(True,int) surprising?
Extension — In 35 minutes build a usage report. Add rejected-row count and explain whether duplicate events are billable.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = [('a',2),('a',3),('b',True)]
    expected = {'a':5}
    actual = solve(sample)
    assert actual == expected, (actual, expected)
    print("Sample passed. Add your own edge cases.")
