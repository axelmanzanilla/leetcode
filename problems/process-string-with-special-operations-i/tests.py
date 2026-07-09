from solution import Solution


if __name__ == "__main__":
    solution = Solution()
    tests = [
        ("a#b%*", "ba"),
        ("z*#", ""),
    ]

    for s, expected in tests:
        result = solution.processStr(s)
        assert result == expected, f"expected {expected!r}, got {result!r}"

    print("All tests passed.")
