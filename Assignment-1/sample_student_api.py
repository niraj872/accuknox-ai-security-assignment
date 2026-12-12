from fastapi import FastAPI
app = FastAPI(title="Student Scores API")
STUDENTS = [
 {"student_id":101,"name":"Aarav","scores":{"Math":88,"Science":92,"English":81}},
 {"student_id":102,"name":"Diya","scores":{"Math":95,"Science":89,"English":94}},
 {"student_id":103,"name":"Kabir","scores":{"Math":76,"Science":84,"English":79}},
 {"student_id":104,"name":"Meera","scores":{"Math":91,"Science":96,"English":90}},
 {"student_id":105,"name":"Ishaan","scores":{"Math":68,"Science":74,"English":72}}
]
@app.get("/health")
def health():
    return {"status":"ok"}
@app.get("/students")
def get_students():
    return {"students":STUDENTS}

@app.get("/")
def home():
    return {
        "message": "Student Scores API is running",
        "docs": "/docs",
        "health": "/health"
    }

