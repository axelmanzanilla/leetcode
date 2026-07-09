from solution import Solution

if __name__ == "__main__":
    solution = Solution()
    tests = [
        (2, [1, 3], 1, [[0, 0], [0, 1]], [True, False]),
        (4, [2, 5, 6, 8], 2, [[0, 1], [0, 2], [1, 3], [2, 3]], [False, False, True, True]),
    ]

    for n, nums, maxDiff, queries, expected in tests:
        result = solution.pathExistenceQueries(n, nums, maxDiff, queries)
        assert result == expected, f"expected {expected}, got {result}"

    print("All tests passed.")
