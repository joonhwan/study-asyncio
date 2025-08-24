import asyncio
import hashlib
import secrets
import logging
from time import perf_counter, time 

logger = logging.getLogger(__name__)

def generate_short_sha1(length:int=6) -> str:
    """6글자 정도의 짧은 SHA1 해시 코드 생성"""
    # 랜덤 데이터 생성
    random_data = secrets.token_bytes(16)
    
    # SHA1 해시 생성
    sha1_hash = hashlib.sha1(random_data).hexdigest()
    
    # 앞에서 지정된 길이만큼 자르기
    return sha1_hash[:length]

async def delay(delay_seconds:int, message:str|None=None) -> None:
    start_time = perf_counter()
    key = generate_short_sha1()
    message = message or "delay"
    logger.info(f"[{key}] --> {message:>12}'ing  {delay_seconds} s")
    # await asyncio.sleep(delay_seconds)
    try:
        await asyncio.sleep(delay_seconds)
        elapsed = perf_counter() - start_time
        logger.info(   f"[{key}] <-- {message:>12}'ed   {elapsed:.2f} s")
    except asyncio.CancelledError:
        # 취소되었음
        elapsed = perf_counter() - start_time
        logger.warning(f"[{key}] !!! {message:>12} ?    {elapsed:.2f} s")
        raise
    # await asyncio.sleep(delay_seconds)
        
    