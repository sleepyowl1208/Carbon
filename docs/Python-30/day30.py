"""Day 30 • Final mock • intervals

Merge overlapping or touching closed intervals. Return sorted tuples without modifying input.
Review question — Why compare against the merged end?
Extension — 35 min coding, 20 min fault diagnosis, 20 min tutor demo with a changed requirement, 15 min explanation and scoring.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = [(5,7),(1,3),(3,6)]
    expected = [(1,7)]
    actual = solve(sample)
    assert actual == expected, (actual, expected)
    assert sample == [(5,7),(1,3),(3,6)], "Input mutated"
    print("Sample passed. Add your own edge cases.")
