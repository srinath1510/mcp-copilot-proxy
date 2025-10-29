import json
import sys
import asyncio
import logging
from typing import Any, Dict


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[logging.StreamHandler(sys.stderr)]
)
logger = logging.getLogger(__name__)

class BasicMCPServer:
    def __init__(self):
        self.request_count = 0


async def main():
    server = BasicMCPServer()
    logger.info("Basic MCP Server is starting...")
    # Simulate server running
    while True:
        await asyncio.sleep(1)
    

if __name__ == "__main__":
    asyncio.run(main())
