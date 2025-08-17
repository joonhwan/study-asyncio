import asyncio 

async def add_one(number:int) -> int:
    return number + 1


async def main() -> None:
    one_plus_one = await add_one(1)
    one_plus_two = await add_one(2)
    print(f"One plus one is {one_plus_one}")
    print(f"One plus two is {one_plus_two}")


asyncio.run(main())