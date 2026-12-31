"""Day 12 • Generators

Yield consecutive batches of up to two items, including the final partial batch.
Review question — What happens on a second pass over a generator?
Extension — Stream document batches with yield. Test a one-shot iterator and empty input.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = [1,2,3]
    expected = [[1,2],[3]]
    actual = list(solve(sample))
    assert actual == expected, (actual, expected)
    print("Sample passed. Add your own edge cases.")
