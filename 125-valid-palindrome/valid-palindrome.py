class Solution:
    def isPalindrome(self, s: str) -> bool:
        result: str = ""
        for ch in s:
            if ch.isalnum():
                result += ch.lower()

        left: int = 0
        right: int = len(result) - 1

        while left < right:
            if result[left] == result[right]:
                left += 1
                right -= 1
            else:
                return False

        return True    