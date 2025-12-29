async def magic_func() -> int:
    return 42


async def fix_this_code() -> int:
    # С этой функцией что-то не так, необходимо разобраться что именно и починить её.
    result = await magic_func()
    return result
