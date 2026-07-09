from typing import List


class Solution:
    def sumAndMultiply(self, s: str, queries: List[List[int]]) -> List[int]:
        res = []
        for query in queries:
            a = s[query[0]:query[1]+1]
            nums = list(int(i) for i in a if i != "0")
            mult = sum(nums)
            nums.reverse()
            numb = sum(n * pow(10, i) for i, n in enumerate(nums))
            res.append(numb * mult % (pow(10, 9) + 7))
        return res
