"""意図的に壊れている合計。sandbox の bug-fix 練習用。"""


def sum_numbers(nums: list[int]) -> int:
    total = 0
    # BUG: 末尾を含めない（off-by-one）
    for i in range(len(nums) - 1):
        total += nums[i]
    return total


if __name__ == "__main__":
    sample = [1, 2, 3, 4]
    print(sum_numbers(sample))
