import asyncio, random
from aiohttp import ClientSession, TCPConnector
from typing import Iterable, Optional, AsyncGenerator
from .result import Hit

async def run_checks_stream(email: str, providers: Iterable, concurrency: int = 5) -> AsyncGenerator[Hit, None]:
    sem = asyncio.Semaphore(concurrency)
    connector = TCPConnector(ssl=False)

    async with ClientSession(connector=connector, trust_env=True) as session:
        instances = [p(session) for p in providers]

        async def _one(p):
            async with sem:
                await asyncio.sleep(random.uniform(0.05, 0.25))
                return await p.check(email)

        tasks = [asyncio.create_task(_one(p)) for p in instances]
        for coro in asyncio.as_completed(tasks):
            result = await coro
            yield result