import json

name_score = {
    "name" : "Ram",
    "marks" : 45
}

with open ("name_score.json", "w", encoding = "utf-8") as f:
    json.dump(name_score, f, indent= 4)


try:
    with open ("name_score.json", "r", encoding =" utf-8") as f:
        data= json.load(f)
        print(data)
except FileNotFoundError:
    print("file not found")