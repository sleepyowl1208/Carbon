"""Day 23 • Tool dispatch

Given (registry,name,arg), invoke only a registered callable. Return None for unknown names.
Review question — Should model text select arbitrary Python functions?
Extension — Register two read-only tools. Validate arguments and check user permission separately before dispatch.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = ({'double':lambda n:n*2},'double',4)
    expected = 8
    actual = solve(sample)
    assert actual == expected, (actual, expected)
    print("Sample passed. Add your own edge cases.")
