def valid_age(age):
    if age < 0:
        return False
    return True
def normalize(text:str)->str:
    text=text.lower()
    for ch in text :
        if ch in ",.;:!?()[]{}\"'’—-/_\\|*#@=":
            text=text.replace(ch," ")
    return text       