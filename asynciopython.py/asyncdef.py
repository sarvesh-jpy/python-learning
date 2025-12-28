import asyncio
#import time
async def brew(name):
    print(f"breeing chai{name}")
    
    await asyncio.sleep(2)
  #  time.sleep(3)
    print(f"finish{name}")
async def main():
    await asyncio.gather(
        brew("masal"),
        brew("sadfsfasd"),
        brew("asfsf")
    )

asyncio.run(main())


