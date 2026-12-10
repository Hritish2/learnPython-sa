student_scores = {
    "ram": 85,
    "sita": 92,
    "gita": 72
}

x = student_scores.get("hari", "not found")

student_scores.update({"hari": 88})
print (student_scores)