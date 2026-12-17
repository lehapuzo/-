def deep_flatten(lst):
    if not lst:
        return []

    first = lst[0]
    rest = lst[1:]

    if isinstance(first, list):
        return deep_flatten(first) + deep_flatten(rest)
    else:
        return [first] + deep_flatten(rest)


complex_lst = [1, [2, [3, 4], 5], 6, [[7], 8]]
print(deep_flatten(complex_lst))
