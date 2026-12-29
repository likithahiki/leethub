class Solution:
    def isNumber(self, s: str) -> bool:
        seen_digit = False
        seen_dot = False
        seen_exp = False

        for i, ch in enumerate(s):
            if ch.isdigit():
                seen_digit = True
            elif ch in "+-":
                # A sign is only valid at index 0 or right after 'e'/'E'
                if i > 0 and s[i - 1] not in "eE":
                    return False
            elif ch == ".":
                # A dot cannot appear twice or inside an exponent
                if seen_dot or seen_exp:
                    return False
                seen_dot = True
            elif ch in "eE":
                # An exponent cannot appear twice and needs a digit before it
                if seen_exp or not seen_digit:
                    return False
                seen_exp = True
                # Reset so at least one digit must follow the exponent
                seen_digit = False
            else:
                return False

        return seen_digit
