import asyncio
from time import sleep
from util import delay, log

logger = log.getLogger()
print = logger.info

 
async def main():
    task = asyncio.create_task(delay(10))
 
    try:
        # await asyncio.wait_for(task, timeout=3)
        await asyncio.wait_for(asyncio.shield(task), 5)
        
        print("Done😊")
    except asyncio.TimeoutError:
        print("Task took longer than five seconds, it will finish soon!")
        try:
            result = await task
            print("Timedout but finished")
        except asyncio.CancelledError:
            print("Task was cancelled!")
            # 필요하다면 task의 상태를 확인하거나 추가 작업 가능
 
asyncio.run(main())