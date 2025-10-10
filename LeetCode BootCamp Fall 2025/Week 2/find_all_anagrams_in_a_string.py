class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        if len(p) > len(s):
            return []

        p_fingerprint = [0] * 26
        for char in p:
            p_fingerprint[ord(char) - ord('a')] += 1
            
        result = []
        window_fingerprint = [0] * 26

        for i in range(len(p)):
            window_fingerprint[ord(s[i]) - ord('a')] += 1

        if p_fingerprint == window_fingerprint:
            result.append(0)

        for i in range(len(p), len(s)):
            window_fingerprint[ord(s[i]) - ord('a')] += 1
            window_fingerprint[ord(s[i - len(p)]) - ord('a')] -= 1

            if p_fingerprint == window_fingerprint:
                start_index = i - len(p) + 1
                result.append(start_index)
                
        return result  