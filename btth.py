from fastapi import FastAPI

app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]


@app.get("/courses")
def get_all_courses():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }


@app.get("/courses/search")
def search_courses(mode: str = None, category: str = None):
    filtered_courses = courses

    if mode is not None:
        temp_list = []
        for course in filtered_courses:
            if course["mode"] == mode:
                temp_list.append(course)
        filtered_courses = temp_list

    if category is not None:
        temp_list = []
        for course in filtered_courses:
            if course["category"] == category:
                temp_list.append(course)
        filtered_courses = temp_list

    return filtered_courses


@app.get("/courses/{course_id}")
def get_course_detail(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return {
                "message": "Tìm thấy khóa học",
                "data": course
            }

    return {
        "message": "Không tìm thấy khóa học"
    }
