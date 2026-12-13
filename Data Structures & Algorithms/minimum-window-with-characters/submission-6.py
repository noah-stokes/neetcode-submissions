class Solution:
    def minWindow(self, s: str, t: str) -> str:
        n = len(s)
        m = len(t)

        # base cases
        if n < m:
            return ""

        freq_t = Counter(t)
        freq_s = Counter(s)

        for k, v in freq_t.items():
            if freq_s[k] < v:
                return ""
        
        # sliding window
        res = [-1, -1]
        resLen = float('inf')

        l = 0
        window = defaultdict(int)
        have = 0
        need = len(freq_t)

        for r in range(n):
            window[s[r]] += 1

            if s[r] in freq_t and window[s[r]] == freq_t[s[r]]:
                have += 1
            
            while have == need:
                cur = s[l:r+1]

                if len(cur) < resLen:
                    res = [l,r]
                    resLen = len(cur)
                
                window[s[l]] -= 1

                if s[l] in freq_t and window[s[l]] < freq_t[s[l]]:
                    have -= 1
                    cont = False
                    
                l += 1
        
        return s[res[0]:res[1]+1] if res != [-1, -1] else ""
                

                    

            

            


            



            
