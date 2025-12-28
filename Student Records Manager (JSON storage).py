import string_modules
print(string_modules.isPalindrome("WAHAW"))
import string_modules as strr
print(strr.isPalindrome("Madam"))
print(strr.isPalindrome("Mafgham"))
print(strr.capital("abdulwahab"))
import json
with open("info.json","w") as f:
    data={"name": "Wahab", "city": "Lahore"}
    json.dump(data,f,indent=4)
with open("info.json","r+") as f:
    data1=json.load(f)
    print(data1)
    data1["city"] = "Karachi"   # modify the dictionary
    f.seek(0)                   # go back to start of file
    json.dump(data1, f, indent=4)
    f.truncate()   
with open("info.json","r") as f:
    data2=json.load(f)
    print(data2)
    