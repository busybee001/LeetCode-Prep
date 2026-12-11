
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        r = ransomNote
        m = magazine
        count = {}

        for i in m:
            count[i] = count.get(i, 0) + 1

        for i in r:
            if i not in count:
                return False

            count[i] -= 1

            if count[i] < 0:
                return False

        return True

        