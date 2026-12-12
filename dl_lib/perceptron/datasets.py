def create_dataset(n: int) -> list[tuple[int, int]]:
    return [(x, x * 2) for x in range(n)]