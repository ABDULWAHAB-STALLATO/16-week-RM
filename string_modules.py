if __name__=="__main__":
    print("string module loaded!")
def isPalindrome(text:str):
    text=text.strip().lower()
    reverse=text[::-1]
    #print(reverse)
    if reverse==text:
        return True
    else:
        return False
def capital(text:str)->str:
    return text.strip().upper()