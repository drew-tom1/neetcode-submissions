class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0

        for ctr in range(2 * len(s) - 1):
            l = ctr // 2
            r = l + ctr % 2

            while l >= 0 and r < len(s) and s[l] == s[r]:
                count += 1
                l -= 1
                r += 1

        return count
            
        