"""Day 01 • Functions and truthiness

Return stripped nonblank strings in order. Ignore nonstrings.
Review question — Why does if item miss some invalid values?
Extension — Clean ARES learner prompts. Test whitespace and duplicate prompts.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = [' hi ',None,0,' ','hi']
    expected = ['hi','hi']
    actual = solve(sample)
    assert actual == expected, (actual, expected)
    assert solve([]) == []
    assert solve([False, 42, None]) == []
    print("Sample passed. Add your own edge cases.")
