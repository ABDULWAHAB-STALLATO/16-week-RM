def normalize(text:str)->str:
    text=text.lower()
    for ch in text :
        if ch in ",.;:!?()[]{}\"'’—-/_\\|*#@=":
            text=text.replace(ch," ")
    return text       
def tokenize (text):
    return text.split()             #will return a list
def unique_words(text_list):        #will take list as arg
    return set(text_list)           #will return a set 
def count_words(token):             #will take list as arg
    dic={}
    for word in token:
        dic[word]=dic.get(word,0)+1
    return dic                      #will return a dictionary     
def top_n(counts: dict[str, int], n: int = 10) -> list[tuple[str, int]]:     #will learn more about it
    return sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:n]
   
text = input("Enter text: ").strip()
print("\n" + "-" * 60)
print("Original Text:")
print(text)

# Step 1: Normalize (lowercase + remove punctuation)
print("-" * 60)
cleaned_text = normalize(text)
print("Cleaned Text:")
print(" ".join(cleaned_text.split()))

# Step 2: Tokenize (split into words)
print("-" * 60)
tokens = tokenize(cleaned_text)
print("Tokens:")
print(tokens)
print(f"Number of Tokens: {len(tokens)}")

# Step 3: Get unique words
print("-" * 60)
unique = unique_words(tokens)
print("Unique Words:")
print(unique)
print(f"Number of Unique Words: {len(unique)}")

# Step 4: Count each word
print("-" * 60)
word_count = count_words(tokens)
print("Word Count:")
for word, count in word_count.items():
    print(f"{word:<15} : {count}")

# Step 5: Ask user for how many top words to show
print("-" * 60)
try:
    n = int(input("How many top words do you want to see? "))
except ValueError:
    print("Invalid input. Showing top 5 words by default.")
    n = 5

# Step 6: Find top N words
print("-" * 60)
top_words = top_n(word_count, n)
print(f"Top {n} Words:")
for word, count in top_words:
    print(f"{word:<15} : {count}")
print("-" * 60)


   
   

# text=input("Enter Text:").strip()
# print("Original Text:",text)
# cleaned_text=normalize(text)
# print("Cleaned Text:"," ".join(cleaned_text.split()),type(cleaned_text))
# tokens=tokenize(cleaned_text)
# print("Tokens:",tokens,type(tokens))
# unique=unique_words(tokens)
# print("Unique Words:",unique,type(unique))
# print("Number of Unique Words:",len(unique))
# word_count=count_words(tokens)
# print("Words Count:",word_count,type(word_count))
# top_words=top_n(word_count,5)
# print("Top 5 Words:",top_words,type(top_words))









# # data = {"a":1,"b":2,"c":1}
# # grouped = {}
# # for k, v in data.items():
# #     grouped.setdefault(v, []).append(k)
# # print(grouped)  # {1: ['a', 'c'], 2: ['b']}
# it = {"cs", "math", "ai"}
# ee = {"signals", "math", "power"}
# both = it & ee        # ?
# only_it = it - ee     # ?
# either_not_both = it ^ ee
# print(both)               # {'math'}
# print(only_it)            # {'cs', 'ai'}
# print(either_not_both)    # {'cs', 'ai', 'signals', 'power'}
# s = "a a b c a b a"
# counts = {}
# for w in s.split():
#     counts[w] = counts.get(w, 0) + 1
# # print counts sorted by frequency desc
# for w, c in sorted(counts.items(), key=lambda value: value[1]):
#     print(f"{w}: {c}")