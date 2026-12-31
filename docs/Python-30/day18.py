"""Day 18 • Queues and graphs

Return BFS visit order from a start node using listed neighbor order. Missing nodes have no neighbors.
Review question — When should a node be marked visited?
Extension — Use deque to traverse tool dependencies. Test cycles and unreachable tools.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = ({'a':['b','c'],'b':['a']},'a')
    expected = ['a','b','c']
    actual = solve(sample)
    assert actual == expected, (actual, expected)
    print("Sample passed. Add your own edge cases.")
