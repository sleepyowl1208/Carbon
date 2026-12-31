"""Day 26 • Agent loop

Scan simulated actions. Return done on final, blocked on unknown, limit after three searches or exhaustion. Only search and final are valid.
Review question — Where is the off-by-one risk?
Extension — Connect model, retrieval and dispatch in a bounded loop. Record each step. Test a model that never stops.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = ['search','search','search','final']
    expected = 'limit'
    actual = solve(sample)
    assert actual == expected, (actual, expected)
    print("Sample passed. Add your own edge cases.")
