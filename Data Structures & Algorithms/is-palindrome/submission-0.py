class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = ""

        for c in s:
            if c.isalnum():
                cleaned += c.lower()
        
        reverse_string = cleaned[::-1]

        return cleaned == reverse_string
        