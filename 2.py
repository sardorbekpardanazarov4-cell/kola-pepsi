def top_note(student):
    name = student["name"]
    top = max(student["notes"])

    return {
        "name": name,
        "top_note": top
    }
