from fastapi import FastAPI, HTTPException

app = FastAPI()

courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000,
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000,
    },
    {
        "id": 3,
        "code": "JS101",
        "name": "JavaScript Basic",
        "level": "beginner",
        "price": 1800000,
    },
]


@app.get("/health")
def health():
    return {"message": "API is running"}


@app.get("/courses")
def get_courses():
    return courses


@app.get("/courses/{course_id}")
def get_course(course_id: int):
    course = next((course for course in courses if course["id"] == course_id), None)

    if course is None:
        raise HTTPException(status_code=404, detail="Không tìm thấy khóa học")

    return course