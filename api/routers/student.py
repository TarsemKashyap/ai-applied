from fastapi import APIRouter,Depends
from pydantic_core import ValidationError
from ..dependencies import get_token_header
from ..model.studentdto import Student

router = APIRouter(
    prefix="/students",
    tags=["students"],
    dependencies=[Depends(get_token_header)]
)

@router.get("/")
async def read_root():    
    return {"Hello": "World"}

@router.get("/{student_id}",tags=["students"])
async def read_student(student_id: int):
    return {"student_id": student_id}

@router.post("/")
async def create_student(student: Student):
    try:
        Student.model_validate(student)
    except ValidationError as e:
        return e.json()
    return {"student": student}