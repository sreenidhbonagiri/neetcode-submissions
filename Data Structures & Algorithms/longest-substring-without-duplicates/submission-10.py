class Solution:
    # So every iteration I want to first check to see if the current letter is in seen or not, and if it is then we need to get rid of that element from the map, and move our left pointer up 1.
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        max_length = 0
        seen = defaultdict(int)

        for right in range(len(s)):
            while s[right] in seen:
                del seen[s[left]]
                left += 1

    

            seen[s[right]] += 1
            curr_length = right - left + 1
            max_length = max(curr_length, max_length)

        return max_length





