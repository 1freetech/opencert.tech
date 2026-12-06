import asyncio

async def model(stop, ready, events):
    events.append('started')
    ready.set()
    try:
        await stop.wait()
    finally:
        events.append('cleanup')

async def main():
    stop, ready = asyncio.Event(), asyncio.Event()
    events = []
    task = asyncio.create_task(model(stop, ready, events))
    await ready.wait()
    assert events == ['started']
    assert not task.done()
    stop.set()
    await asyncio.wait_for(task, 1)
    assert events == ['started', 'cleanup'] and task.done()
    print('3/3 reference-model assertions passed')

asyncio.run(main())
