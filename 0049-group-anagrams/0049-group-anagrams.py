class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}

        for str in strs:
            key = tuple(sorted(str))

            if key not in groups:
                groups[key] = []

            groups[key].append(str)
        return list(groups.values())