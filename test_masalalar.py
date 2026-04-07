def longestCommonPrefix(self, strs: List[str]) -> str:
    max_count = 0
    max_str = ""
    for x in strs:
        i = len(x)
        while i >= 0:
            k = 1
            count = 0
            while k <= len(strs):
                if x[0:i] in strs[k]:
                    count += 1
            if count > max_count:
                max_str = x[0:i]
            i -= 1