from fastapi import FastAPI
app=FastAPI()
students = [
    {"id": 1, "full_name": "Tran Thi B", "email": "existing@gmail.com"}
]
@app.post('/students')
def create_student(full_name: str, email: str, age: int, course: str, phone: str):
    if len(full_name.strip()) < 3:
        return {"error": "Họ tên phải có ít nhất 3 ký tự"}

    if "@" not in email:
        return {"error": "Email không đúng định dạng"}

    for s in students:
        if s["email"] == email:
            return {"error": "Email đã tồn tại trong hệ thống"}

    new_student = {
        "id": len(students) + 1,
        "full_name": full_name,
        "email": email,
        "age": age,
        "course": course,
        "phone": phone
    }
    students.append(new_student)

    return {"message": "Thêm học viên thành công", "data": new_student}
    