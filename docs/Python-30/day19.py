"""Day 19 • Async basics

Await a supplied async function once with the provided value and return the result.
Review question — What is returned if await is missing?
Extension — Use asyncio.sleep to simulate model latency. Predict execution order before running two calls.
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
    sample = (double,3)
    expected = 6
    actual = asyncio.run(solve(sample))
    assert actual == expected, (actual, expected)
    print("Sample passed. Add your own edge cases.")
