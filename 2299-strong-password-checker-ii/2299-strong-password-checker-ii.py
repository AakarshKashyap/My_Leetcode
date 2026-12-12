class Solution(object):
    def strongPasswordCheckerII(self, password):
        if len(password) < 8:
            return False
        lower = False
        upper = False
        digit = False
        special = False
        for i in range(len(password)):
            if i > 0 and password[i] == password[i-1]:
                return False
            if password[i].islower():
                lower = True
            if password[i].isupper():
                upper = True
            if password[i].isdigit():
                digit = True
            if password[i] in "!@#$%^&*()-+":
                special = True
        return lower and upper and digit and special

        
        
        
        
        