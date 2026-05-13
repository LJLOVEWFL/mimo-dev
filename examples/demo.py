"""Demo: using mimo-dev as a Python library."""

import asyncio
from mimo_dev.client import ask


async def main():
    # Simple code explanation
    code = """
def fibonacci(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
"""

    result = await ask(
        f"Explain this Python code:\n{code}",
        system="You are a Python expert. Be concise.",
    )
    print(result)


if __name__ == "__main__":
    asyncio.run(main())
