import json
file_path = "students.json"
updated_file_path = "updated_score.json"

def update_records(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            f.close()

            for item in data:
                if item["score"] >=50:
                    item["status"] = "pass"
                else:
                    item["status"] = "fail"
        out_file = open(updated_file_path, 'w')
        json.dump(data, out_file, indent=4)
        out_file.close()
    except FileNotFoundError:
        print(f"File {file_path} not found. Creating a new file.")
        data = []

update_records(file_path)     