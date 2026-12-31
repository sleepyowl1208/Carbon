"""Day 29 • Customer change

Filter (tenant,doc) pairs to return only doc names matching the requested tenant. Missing or empty tenant returns [].
Review question — What if two tenants share a cache key?
Extension — Add tenant filtering before ranking using trusted caller context. Test identical queries across tenants. Review an AI-proposed cache change.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = ('A',[('B','private'),('A','public')])
    expected = ['public']
    actual = solve(sample)
    assert actual == expected, (actual, expected)
    print("Sample passed. Add your own edge cases.")
