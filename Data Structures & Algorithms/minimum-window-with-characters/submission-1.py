from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if len(t) > len(s):
            return ""

        required = Counter(t)
        gotten = {char: 0 for char in required}
        need = len(required)
        have = 0

        ans = (float("inf"), [None, None])

        left = 0

        for right in range(0, len(s)):

            if s[right] in gotten:

                gotten[s[right]] += 1

                if gotten[s[right]] == required[s[right]]:
                    have += 1

            #remove outgoing element
            while have == need:

                if right-left+1 < ans[0]:
                    ans = (right-left+1, [left, right+1])

                if s[left] in gotten:

                    gotten[s[left]] -= 1

                    if gotten[s[left]] < required[s[left]]:

                        have -= 1

                left += 1

        return "" if ans[0] == float("inf") else s[ans[1][0]:ans[1][1]]

        
        