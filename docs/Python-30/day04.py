"""Day 04 • References and copying

Return a copy with 'new' appended to its tags list. Preserve input.
Review question — Why can a shallow copy change the original?
Extension — Create two session histories. Update one and prove isolation.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = {'tags':['a']}
    expected = {'tags':['a','new']}
    actual = solve(sample)
    assert actual == expected, (actual, expected)
    assert sample == {'tags':['a']}, "Input mutated"
    print("Sample passed. Add your own edge cases.")
