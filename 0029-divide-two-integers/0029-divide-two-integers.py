class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        INT_MAX = 2**31 - 1
        INT_MIN = -(2**31)

        # Handle the single 32-bit signed overflow case: -2^31 / -1 = 2^31
        if dividend == INT_MIN and divisor == -1:
            return INT_MAX

        # Result is negative if signs differ
        negative = (dividend < 0) ^ (divisor < 0)

        a = abs(dividend)
        b = abs(divisor)
        quotient = 0

        # Subtract the largest shifted multiple (b * 2^k) at each step
        while a >= b:
            temp = b
            multiple = 1
            while a >= (temp << 1):
                temp <<= 1
                multiple <<= 1
            a -= temp
            quotient += multiple

        if negative:
            quotient = -quotient

        # Clamp to the 32-bit signed integer range
        return max(INT_MIN, min(INT_MAX, quotient))
