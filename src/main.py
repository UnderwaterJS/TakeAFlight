import asyncio
import logging
from datasource.database import init_db

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

async def main():
    init_db()

if __name__ == "__main__":
    asyncio.run(main())