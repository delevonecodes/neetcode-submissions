class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}

        for word in strs:
            current_anagram = "".join(sorted(word))
            if current_anagram in anagrams:
                anagrams[current_anagram].append(word)
            else:
                anagrams[current_anagram] = [word]
        
        return [group for group in anagrams.values()]