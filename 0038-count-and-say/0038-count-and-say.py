class Solution:
    def countAndSay(self, n: int) -> str:
        res = "1"

        for _ in range(n - 1):
            parts = []
            i = 0
            while i < len(res):
                count = 1
                while i + count < len(res) and res[i + count] == res[i]:
                    count += 1
                parts.append(f"{count}{res[i]}")
                i += count
            res = "".join(parts)

        return res
