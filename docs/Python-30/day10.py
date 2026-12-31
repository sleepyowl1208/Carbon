"""Day 10 • Classes and dataclasses

Sort (id,score) pairs by descending score then ascending id.
Review question — How do ties affect reproducibility?
Extension — Model a SearchHit dataclass. Build a retriever that owns its documents. Explain self.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = [('b',2),('a',2),('c',3)]
    expected = [('c',3),('a',2),('b',2)]
    actual = solve(sample)
    assert actual == expected, (actual, expected)
    print("Sample passed. Add your own edge cases.")
