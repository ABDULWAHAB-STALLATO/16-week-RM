import json
with open("students_record.json","r")as f:
    raw_record=json.load(f)
print("Raw Data:",raw_record,type(raw_record))    
clean_names=[dic["name"].strip().title() for dic in raw_record if dic["name"].strip()]
valid_ages=[int(dic["age"]) for dic in raw_record if any(ch.isdigit() for ch in dic["age"])]
students_with__valid_age=[{"name":dic["name"].strip().title(),"age":int(dic["age"]),"email":dic["email"]} for dic in raw_record if dic["name"].strip() and  dic["age"].isdigit()]
students_with__allthinigs_valid=[{"name":dic["name"].strip().title(),"age":int(dic["age"]),"email":dic["email"].strip().lower()} for dic in raw_record if dic["name"].strip() and any(ch.isdigit() for ch in dic["age"]) and "@" in dic["email"] and dic["email"].count("@")==1 ]
domain={dic["email"].strip().lower().split("@")[1] for dic in raw_record if dic["name"].strip() and any(ch.isdigit() for ch in dic["age"]) and "@" in dic["email"] and dic["email"].count("@")==1 }
has_invalid_email=all("@" in dic["email"] and dic["email"].count("@")==1 for dic in raw_record )
avg_valid_age=sum(valid_ages)/len(valid_ages)
print("Students with all things valid:",students_with__allthinigs_valid)
print("Clean Names:",clean_names)
print("Valid Ages:",valid_ages)
print("Students with Valid Age:",students_with__valid_age)
print("Email Domains:",domain)
print("All emails valid?:",has_invalid_email)
print("Average of Valid Ages:",avg_valid_age)

# instead digit check use string.isdigit() method to check age validity