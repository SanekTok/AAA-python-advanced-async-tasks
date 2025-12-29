import asyncio

async def task_1(i: int, ):
    if i == 0:
        return

    if i > 5:
        await task_2(i // 2)
    else:
        await task_2(i - 1)


async def task_2(i: int):
    if i == 0:
        return

    if i % 2 == 0:
        await task_1(i // 2)
    else:
        await task_2(i - 1)


async def coroutines_execution_order(i: int = 42) -> int:
    # Отследите порядок исполнения корутин при i = 42 и верните число, соответствующее ему.
    #
    # Когда поток управления входит в task_1 добавьте к результату цифру 1, а когда он входит в task_2,
    # добавьте цифру 2.
    #
    # Пример:
    # i = 7
    # return 12212
    result = []

    original_task_1 = globals()['task_1']
    original_task_2 = globals()['task_2']

    async def track_task_1(i: int):
        result.append(1)
        await original_task_1(i)

    async def track_task_2(i: int):
        result.append(2)
        await original_task_2(i)


    globals()['task_1'] = track_task_1
    globals()['task_2'] = track_task_2

    try:
        await track_task_1(i)
    finally:
        globals()['task_1'] = original_task_1
        globals()['task_2'] = original_task_2

    return int(''.join(map(str, result)))

async def main():
    print(await coroutines_execution_order(7))

if __name__ == "__main__":
    asyncio.run(main())
