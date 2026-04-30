#leetcode

class Solution:
    def longestPalindrome(self, s: str) -> str: 
        if not s:
            return ""
        
        start, max_length = 0, 1
        
        for i in range(len(s)):
            # Odd length palindrome
            left, right = i, i
            while left >= 0 and right < len(s) and s[left] == s[right]:
                current_length = right - left + 1
                if current_length > max_length:
                    start = left
                    max_length = current_length
                left -= 1
                right += 1
            
            # Even length palindrome
            left, right = i, i + 1
            while left >= 0 and right < len(s) and s[left] == s[right]:
                current_length = right - left + 1
                if current_length > max_length:
                    start = left
                    max_length = current_length
                left -= 1
                right += 1
        
        return s[start:start + max_length]
    
# Example usage:
solution = Solution()
print(solution.longestPalindrome("babad"))  # Output: "aba" or "bab"
print(solution.longestPalindrome("cbbd"))   # Output: "bb"
print(solution.longestPalindrome("aqqaswa"))      # Output: "qq"
print(solution.longestPalindrome("acc"))     # Output: "cc"


