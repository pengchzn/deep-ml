def matrix_dot_vector(a: list[list[int | float]], b: list[int | float]) -> list[int | float] | int:
    # 如果矩阵为空，或任意一行的列数与向量长度不匹配，返回 -1
    if not a or any(len(row) != len(b) for row in a):
        return -1

    # 计算矩阵每一行与向量的点积
    return [sum(x * y for x, y in zip(row, b)) for row in a]