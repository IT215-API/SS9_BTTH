from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from datetime import datetime

app = FastAPI()

courses_db = [
    {
        "id": 1,
        "course_name": "FastAPI Masterclass",
        "duration_hours": 32,
        "price": 1500000,
        "status": "active",
        "created_at": "2026-07-01T02:00:00Z"
    },
    {
        "id": 2,
        "course_name": "NextJS Next-Level",
        "duration_hours": 45,
        "price": 1800000,
        "status": "active",
        "created_at": "2026-07-01T03:15:00Z"
    }
]


class CourseCreate(BaseModel):
    course_name: str = Field(min_length=5)
    duration_hours: int = Field(gt=0)
    price: int = Field(ge=0)


def current_time():
    return datetime.now().strftime("%Y-%m-%dT%H:%M:%SZ")

@app.get("/courses", status_code=status.HTTP_200_OK)
def get_courses():
    return {
        "statusCode": 200,
        "message": "Lấy danh sách khóa học thành công!",
        "data": courses_db,
        "error": None,
        "timestamp": current_time(),
        "path": "/courses"
    }

@app.post("/courses", status_code=status.HTTP_201_CREATED)
def create_course(course: CourseCreate):

    for item in courses_db:
        if item["course_name"].lower() == course.course_name.lower():
            raise HTTPException(
                status_code=400,
                detail="ERR-EDU-01: Course name duplicates an existing record in memory array."
            )   

    new_course = {
        "id": len(courses_db) + 1,
        "course_name": course.course_name,
        "duration_hours": course.duration_hours,
        "price": course.price,
        "status": "active",
        "created_at": current_time()
    }

    courses_db.append(new_course)

    return {
        "statusCode": 201,
        "message": "Tạo mới khóa học thành công!",
        "data": new_course,
        "error": None,
        "timestamp": current_time(),
        "path": "/courses"
    }

@app.delete("/courses/{course_id}", status_code=status.HTTP_200_OK)
def delete_course(course_id: int):

    for course in courses_db:
        if course["id"] == course_id:
            courses_db.remove(course)

            return {
                "statusCode": 200,
                "message": "Xóa khóa học thành công!",
                "data": None,
                "error": None,
                "timestamp": current_time(),
                "path": f"/courses/{course_id}"
            }

    raise HTTPException(    
        status_code=404,
        detail="ERR-EDU-02: Target course ID can not be found."
    )