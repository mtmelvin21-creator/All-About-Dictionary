student_data = {
    "id1": {"name": "Sara",  "Class": "V", "Subject": "English, Math, Science"},
    "id2": {"name": "David",  "Class": "V", "Subject": "English, Math, Science"},
    "id3": {"name": "David",  "Class": "V", "Subject": "English, Math, Science"},
    "id4": {"name": "Surya",  "Class": "V", "Subject": "English, Math, Science"},


    
}


result = {}
seen = set()

for student_id, details in student_data.items():
    unique_key = (details["name"], details["Class"], details["Subject"])
    if unique_key not in seen:
        seen.add(unique_key)
        result[student_id] = details

for k, v in result.items():
    print(k, ":", v)