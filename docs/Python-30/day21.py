"""Day 21 • Mock 3 • failure handling

Await a supplied zero-argument function with a 0.05 second deadline. Return None on timeout.
Review question — What if the function raises ValueError?
Extension — Use asyncio.wait_for. Test fast success, timeout and unexpected error. Explain threads versus processes for CPU-heavy work.
"""
import asyncio

async def double(n):
    return n * 2

async def slow():
    await asyncio.sleep(0.01)
    return 'slow'

async def fast():
    return 'fast'

async def delayed():
    await asyncio.sleep(0.2)
    return 'late'


async def solve(data):
    raise NotImplementedError("Replace this line with your attempt")


if __name__ == "__main__":
    sample = delayed
    expected = None
    actual = asyncio.run(solve(sample))
    assert actual == expected, (actual, expected)
    print("Sample passed. Add your own edge cases.")
