class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        h = {}

        for i in arr1:
            h[i] = h.get(i, 0) + 1

        res = []

        for i in arr2:
            for _ in range(h[i]):
                res.append(i)
            del h[i]

        rem = []

        for i in h:
            for _ in range(h[i]):
                rem.append(i)

        rem.sort()
        res.extend(rem)

        return res