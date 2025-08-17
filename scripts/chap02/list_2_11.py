import asyncio
from util import delay, log

logger = log.getLogger()

SECONDS = 10

async def main():
    long_task = asyncio.create_task(delay(SECONDS, "long work"))

    elapsed = 0
    
    while not long_task.done():
        await asyncio.sleep(1)
        elapsed += 1
        logger.info(f"Elapsed time: {elapsed} seconds")
        if elapsed >= SECONDS/2:
            long_task.cancel()
            break
            
    try:
        logger.info("await for long_task")
        await long_task
        logger.info("you never will see this")
    except asyncio.CancelledError:    
        logger.info("our task was cancelled")
    
        

asyncio.run(main())