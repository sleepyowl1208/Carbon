"""Day 11 • Composition and callables

Apply a list of unary functions left to right to a starting value supplied as (value, functions).
Review question — What if a callback returns None?
Extension — Inject a fake model into a tutor. Replace it without editing the tutor. Describe a Protocol.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = (2,[lambda x:x+1,lambda x:x*3])
    expected = 9
    actual = solve(sample)
    assert actual == expected, (actual, expected)
    print("Sample passed. Add your own edge cases.")
