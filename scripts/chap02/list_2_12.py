import asyncio
from time import sleep
from util import delay, log

logger = log.getLogger()
print = logger.info

async def main():
    delay_task = asyncio.create_task(delay(10))
    try:
        # print("here")
        # sleep(5)
        result = await asyncio.wait_for(delay_task, timeout=3)
        print(result)
    except asyncio.exceptions.TimeoutError:
        print('Got a timeout!')
        print(f'Was the task cancelled? {delay_task.cancelled()}')
 
asyncio.run(main())