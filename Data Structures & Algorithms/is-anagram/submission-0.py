class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        map_1,map_2 = dict(),dict()
        for e in s:
            if e not in map_1:
                map_1[e] = 1
            else:
                map_1[e] += 1
        for e in t:
            if e not in map_2:
                map_2[e] = 1
            else:
                map_2[e] += 1
        return map_1 == map_2