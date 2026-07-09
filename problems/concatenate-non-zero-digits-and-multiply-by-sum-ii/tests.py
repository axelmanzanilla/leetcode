from solution import Solution


if __name__ == "__main__":
    solution = Solution()
    tests = [
        ("10203004", [[0, 7], [1, 3], [4, 6]], [12340, 4, 9]),
        ("1000", [[0, 3], [1, 1]], [1, 0]),
        ("9876543210", [[0, 9]], [444444137]),
    ]

    for s, queries, expected in tests:
        result = solution.sumAndMultiply(s, queries)
        assert result == expected, f"expected {expected}, got {result}"

    print("All tests passed.")
