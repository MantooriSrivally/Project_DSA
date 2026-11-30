class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = ""
        for letter in s:
            if (ord(letter)>=65 and ord(letter)<=90) or ord(letter) in range(97,123) or ord(letter) in range(48,58):
                cleaned+=letter
        cleaned=cleaned.lower()
        #return True if cleaned == cleaned[::-1] else False
        reversedStr=cleaned
        left,right=0,len(cleaned)-1
        while left<right:
            if cleaned[left]!=cleaned[right]:
                return False
            left+=1
            right-=1

        return  True 

