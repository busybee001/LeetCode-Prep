class Solution:
    def frequencySort(self, s: str) -> str:
        count = {}
        freq = [[] for i in range(len(s) + 1)]

        for c in s:
            count[c] = count.get(c, 0) + 1

        for c, freq_count in count.items():
            freq[freq_count].append(c)

        res = ""

        for i in range(len(freq) - 1, 0, -1):
            for c in freq[i]:
                res += c * i

        return res

        