"""Day 27 • Evaluation

Return accuracy for (expected,actual) pairs as a fraction. Return None for no cases.
Review question — Why is an empty run different from zero accuracy?
Extension — Create 10 labeled questions including no-answer cases. Compare retrieval top-1 hits before and after a ranking change.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = [('a','a'),('b','a')]
    expected = 0.5
    actual = solve(sample)
    assert actual == expected, (actual, expected)
    print("Sample passed. Add your own edge cases.")
