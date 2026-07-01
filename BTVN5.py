from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr, Field, validator
from typing import Optional
import uuid

app = FastAPI()

# Model định nghĩa dữ liệu đầu vào
class StudentRegister(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    age: int = Field(..., ge=15, le=60)
    phone: str = Field(..., min_length=10, max_length=11)
    course: str
    note: Optional[str] = Field(None, max_length=200)

    # Validate phone chỉ chứa chữ số
    @validator('phone')
    def phone_must_be_digits(cls, v):
        if not v.isdigit():
            raise ValueError("Số điện thoại chỉ được chứa chữ số")
        return v

    # Chuẩn hóa note (Gợi ý 1)
    @validator('note')
    def normalize_note(cls, v):
        if v:
            return v.lower()
        return v

@app.post("/students/register", status_code=status.HTTP_201_CREATED)
def register_student(student: StudentRegister):
    # Tạo mã học viên (Gợi ý 2)
    student_id = f"HV-{uuid.uuid4().hex[:6].upper()}"
    
    return {
        "message": "Đăng ký học viên thành công",
        "student_id": student_id,
        "data": student
    }