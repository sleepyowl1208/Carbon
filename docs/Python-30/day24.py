"""Day 24 • Retrieval

Given (query,docs), return indices of docs sharing at least one word, ranked by number of distinct shared words descending then index ascending. Lowercase and split on whitespace.
Review question — Do repeated words inflate scores?
Extension — Build a local search tool over three synthetic lessons. Return source IDs. Test no match.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = ('a b',['a','b a','x'])
    expected = [1,0]
    actual = solve(sample)
    assert actual == expected, (actual, expected)
    print("Sample passed. Add your own edge cases.")
