"""Day 20 • Concurrent I/O

Run supplied zero-argument async functions concurrently and return results in input order.
Review question — Does output order prove concurrency?
Extension — Use asyncio.gather. Instrument start and finish events. Then cap active calls at two with a semaphore.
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
    sample = [slow,fast]
    expected = ['slow','fast']
    actual = asyncio.run(solve(sample))
    assert actual == expected, (actual, expected)
    print("Sample passed. Add your own edge cases.")
