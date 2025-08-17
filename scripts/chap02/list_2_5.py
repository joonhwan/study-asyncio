import asyncio
from asyncpy import generate_short_sha1


 
async def hello_world_message() -> str:
    await asyncio.sleep(1)
    return "Hello World!"
 
async def main() -> None:
    message = await hello_world_message()
    print(message)
 
asyncio.run(main())