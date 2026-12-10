class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned_sentence = [char.lower() for char in s if char.isalnum()]
        l, r = 0, len(cleaned_sentence) - 1
        while l < r:
            if cleaned_sentence[l].lower() != cleaned_sentence[r].lower():
                return False
            l+=1
            r-=1
        return True