from fastapi import Depends, status, HTTPException, APIRouter
from sqlalchemy.orm import Session

from database import get_db 
import schemas, models, utils


router = APIRouter(
    prefix = "/user",
    tags = ["Users"]
)

@router.post("/", response_model = schemas.UserRead, status_code=status.HTTP_201_CREATED)
def create_user(user: schemas.UserCreate, db: Session=Depends(get_db)):
    
    if db.query(models.User).filter(models.User.email == user.email).first():
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"This email is already regestered before.")
    
    hashed_password = utils.hash(user.password)
    user.password = hashed_password 
    
    new_user = models.User(**user.dict())   
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    

    return new_user

# public for everyone 
@router.get("/{user_id}", response_model=schemas.UserRead, status_code=status.HTTP_200_OK)
def get_user(user_id: int, db: Session=Depends(get_db)):
    
    user = db.query(models.User).filter(models.User.id == user_id).first()
    
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"user with id: {user_id} is not exist")
    
    return user 