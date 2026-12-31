"""Day 08 • Modules and files

Parse newline-separated JSON objects into a list. Skip malformed lines and nonobjects.
Review question — How could a bad line erase good rows?
Extension — Split parser and CLI. Read a UTF-8 file with with and guard the entry point. Create a venv.
"""

def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = '{}\nX\n[]'
    expected = [{}]
    actual = solve(sample)
    assert actual == expected, (actual, expected)
    print("Sample passed. Add your own edge cases.")
