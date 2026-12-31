"""Day 25 • Structured model output

Accept a dict only if answer is a nonblank string and source is an allowed ID. Return bool for (dict,allowed).
Review question — Does a valid source ID prove factual support?
Extension — Use a scripted fake model. Reject invented IDs. Add a separate manual check for whether the source supports the answer.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = ({'answer':'ok','source':'x'},['y'])
    expected = False
    actual = solve(sample)
    assert actual == expected, (actual, expected)
    print("Sample passed. Add your own edge cases.")
