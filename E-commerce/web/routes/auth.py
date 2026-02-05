from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from web.auth.oauth2 import get_current_admin
from web.models.user import User
from web.schemas.user import UserCreate, UserResponse
from web.dependencies import get_db
from web.auth.password import hash_password, verify_password
from web.oauth.jwt import create_access_token
from web.auth.oauth2 import get_current_user

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

# --------------------------
# Registration Endpoint
# --------------------------
@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    # Check if user already exists
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    # Hash password
    hashed_pwd = hash_password(user.password)

    # Create new user
    new_user = User(
        email=user.email,
        password=hashed_pwd
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

# --------------------------
# Login Endpoint (Swagger-friendly)
# --------------------------
@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # form_data.username is email
    email = form_data.username
    password = form_data.password

    db_user = db.query(User).filter(User.email == email).first()
    if not db_user or not verify_password(password, db_user.password):
        raise HTTPException(
            status_code=400,
            detail="Invalid credentials"
        )

    access_token = create_access_token(data={"sub": db_user.email})
    return {"access_token": access_token, "token_type": "bearer"}

# --------------------------
# Protected Route Example
# --------------------------
@router.get("/me", response_model=UserResponse)
def read_logged_in_user(current_user: User = Depends(get_current_user)):
    return current_user

@router.get("/admin-dashboard")
def admin_dashboard(current_admin: User = Depends(get_current_admin)):
    return {"message": f"Welcome Admin {current_admin.email}!"}
