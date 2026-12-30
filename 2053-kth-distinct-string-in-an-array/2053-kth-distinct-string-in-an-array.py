class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = Counter(arr)
        distinct = [s for s in arr if freq[s] == 1]
        return distinct[k - 1] if len(distinct) >= k else ""