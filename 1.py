import json 

students= {
    "name": "bobur", 
    "age": 15,
    "coures" :"Foundation-Backent"
}

print(type(students))

new_json = json.dumps(students)
print(type(new_json))
print(type(new_json))



new_dict = json.dumps(students)
print(type(new_dict))
print(new_dict)

