class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        revNum = 0
        dup = x
         
        while x > 0:
            lastDigit = x%10
            x = x//10
            revNum = (revNum*10)+ lastDigit

        return revNum == dup