# from fastapi import APIRouter, Depends, HTTPException
# from sqlalchemy.orm import Session

# from app.database.database import get_db

# from app.schemas.auth import (
#     RegisterRequest,
#     LoginRequest,
#     UserResponse,
#     TokenResponse
# )

# from app.auth.auth_service import (
#     register_user,
#     login_user
# )

# router = APIRouter(
#     prefix="/auth",
#     tags=["Authentication"]
# )


# @router.post(
#     "/register",
#     response_model=UserResponse
# )
# def register(
#     request: RegisterRequest,
#     db: Session = Depends(get_db)
# ):

#     try:

#         return register_user(
#             db=db,
#             name=request.name,
#             email=request.email,
#             password=request.password
#         )

#     except ValueError as e:

#         raise HTTPException(
#             status_code=400,
#             detail=str(e)
#         )



# def login(
#     request: LoginRequest,
#     db: Session = Depends(get_db)
# ):

#     try:

#         return login_user(
#             db=db,
#             email=request.email,
#             password=request.password
#         )

#     except ValueError as e:

#         raise HTTPException(
#             status_code=401,
#             detail=str(e)
#         )

from sqlalchemy.orm import Session

from app.database.models import User
from app.auth.hashing import hash_password, verify_password
from app.auth.jwt_handler import create_access_token


def register_user(
    db: Session,
    name: str,
    email: str,
    password: str
):
    """
    Register a new user.
    """

    # Check if email already exists
    existing_user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    if existing_user:
        raise ValueError("Email already registered.")

    # Hash the password
    hashed_password = hash_password(password)

    # Create new user
    new_user = User(
        name=name,
        email=email,
        password_hash=hashed_password
    )

    # Save user to database
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def login_user(
    db: Session,
    email: str,
    password: str
):
    """
    Authenticate user and return JWT token.
    """

    # Find user by email
    user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    if not user:
        raise ValueError("Invalid email or password.")

    # Verify password
    if not verify_password(password, user.password_hash):
        raise ValueError("Invalid email or password.")

    # Generate JWT token
    access_token = create_access_token(
        {
            "sub": user.email
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }