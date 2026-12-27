class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:
        n = len(s)
        if n < 4 or n > 12:
            return []

        result = []
        parts = []

        def backtrack(start: int) -> None:
            if len(parts) == 4:
                if start == n:
                    result.append(".".join(parts))
                return

            remaining_parts = 4 - len(parts)
            remaining_chars = n - start
            if remaining_chars < remaining_parts or remaining_chars > remaining_parts * 3:
                return

            for length in range(1, 4):
                if start + length > n:
                    break

                segment = s[start : start + length]
                if (length > 1 and segment[0] == "0") or int(segment) > 255:
                    continue

                parts.append(segment)
                backtrack(start + length)
                parts.pop()

        backtrack(0)
        return result
