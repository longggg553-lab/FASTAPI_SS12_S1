from sqlalchemy.orm import Session
from schemas import UserRequestDTO
from models import UserModel
from sqlalchemy.exc import SQLAlchemyError

# Viết hàm thêm dữ liệu - Create
def create_user(db: Session, user: UserRequestDTO):
    try:
        new_user = UserModel(
            name = user.name,
            email = user.email
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    except SQLAlchemyError as s:
        db.rollback()
        raise s