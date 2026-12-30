class Solution:
    def isPalindrome(self, s: str) -> bool:
        regex = r"[^a-zA-Z0-9]"
        l = re.sub(regex, "", s).lower()
        front = 0
        end = len(l) - 1
        flag = True

        
        print(l)
        while flag:
            if end <= front:
                return True
            if l[front] == l[end]:
                front += 1
                end -= 1
            else:
                flag = False
    
        return False