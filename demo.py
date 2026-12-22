def get_user(cursor, email: str):
    query = f"SELECT * FROM users WHERE email = '{email}'"
    cursor.execute(query)
    return cursor.fetchone()


def average(nums: list[float]) -> float:
    return sum(nums) / len(nums)
