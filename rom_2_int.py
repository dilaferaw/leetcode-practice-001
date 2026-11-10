class Solution:
    def romanToInt(self, s: str) -> int:
        r_nums =  {
                    'I':1,
                    'V':5,
                    'X':10,
                    'L':50,
                    'C':100,
                    'D':500,
                    'M':1000
               }
        edge_r_nums = {
               'IV':4,
               'IX':9,
               'XL':40,
               'XC':90,
               'CD':400,
               'CM':900
               }
        r_list = list(r_nums.keys())
        edge_list = list(edge_r_nums.keys())
        n = 0
        value = 0

        for n in range(len(edge_list)):
            while edge_list[n] in s:
                value += edge_r_nums[edge_list[n]]
                s = s.replace(edge_list[n], '', 1)

        for n in range(len(r_list)):
            while r_list[n] in s:
                value += r_nums[r_list[n]]
                s = s.replace(r_list[n], '', 1)

        return value

sol = Solution()
print(sol.romanToInt(input('give me a roman numeral: ')))
