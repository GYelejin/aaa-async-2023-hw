async def task_1(i: int):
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
    await task_1(i)

    # Trace:
    # task_1(42) -> 1 -> task_2(21) -> 2 -> task_2(20) -> 2 -> task_1(10) -> 1
    # -> task_2(5) -> 2 -> task_2(4) -> 2 -> task_1(2) -> 1 -> task_2(1) -> 2
    # -> task_2(0) -> 2
    return 122122122
