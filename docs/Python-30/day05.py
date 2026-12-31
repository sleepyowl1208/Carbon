"""Day 05 • Scope and defaults

Return a fresh list containing the supplied string on each call.
Review question — What happens when history=[] is a default argument?
Extension — Write add_turn(text, history=None). Test two independent callers and one existing history.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = 'a'
    expected = ['a']
    actual = solve(sample)
    assert actual == expected, (actual, expected)
    assert solve("b") == ["b"]
    print("Sample passed. Add your own edge cases.")
