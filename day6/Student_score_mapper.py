students = ["Ram", "Sita", "Hari", "Gita" ]
scores = [45, 82, 67, 38]

passed_students = {name:"pass" for name, score in zip(students, scores) if score >= 60 }

print (passed_students)

  
