"""Day 06 • Exceptions and JSON

Parse a JSON object string. Return None on invalid JSON or other shapes.
Review question — What does except Exception hide?
Extension — Use json.loads and catch JSONDecodeError. Test malformed JSON and a valid empty object.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = '[]'
    expected = None
    actual = solve(sample)
    assert actual == expected, (actual, expected)
    print("Sample passed. Add your own edge cases.")
