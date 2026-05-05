import uuid

from fastapi import APIRouter, HTTPException, Request
from passlib.context import CryptContext
from pydantic import BaseModel, EmailStr, Field

from database import chats_collection
from dependencies import CurrentUserIdDep
from security import create_access_token, create_refresh_token, decode_refresh_token

router = APIRouter(prefix="/users", tags=["users"])

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6)
    full_name: str | None = None


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserProfileUpdate(BaseModel):
    full_name: str | None = None
    email: EmailStr | None = None


class UserPublic(BaseModel):
    user_id: str
    email: str
    full_name: str | None = None


class RefreshRequest(BaseModel):
    refresh_token: str


def _hash_password(password: str) -> str:
    return pwd_context.hash(password)


def _verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)


def _user_public(doc: dict) -> UserPublic:
    return UserPublic(
        user_id=doc["_id"],
        email=doc["email"],
        full_name=doc.get("full_name"),
    )


@router.post("", response_model=UserPublic)
def create_user(body: UserCreate, request: Request):
    users_coll = request.app.state.users_collection
    email_lower = body.email.lower().strip()
    if users_coll.find_one({"email": email_lower}):
        raise HTTPException(status_code=409, detail="Email already registered")

    user_id = str(uuid.uuid4())
    doc = {
        "_id": user_id,
        "email": email_lower,
        "password_hash": _hash_password(body.password),
        "full_name": body.full_name.strip() if body.full_name else None,
    }
    users_coll.insert_one(doc)
    return _user_public(doc)


@router.get("/me", response_model=UserPublic)
def get_profile(user_id: CurrentUserIdDep, request: Request):
    users_coll = request.app.state.users_collection
    user = users_coll.find_one({"_id": user_id})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return _user_public(user)


@router.patch("/me", response_model=UserPublic)
def edit_profile(body: UserProfileUpdate, user_id: CurrentUserIdDep, request: Request):
    users_coll = request.app.state.users_collection
    user = users_coll.find_one({"_id": user_id})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    updates: dict = {}
    if body.full_name is not None:
        updates["full_name"] = body.full_name.strip() or None
    if body.email is not None:
        new_email = body.email.lower().strip()
        existing = users_coll.find_one({"email": new_email, "_id": {"$ne": user_id}})
        if existing:
            raise HTTPException(status_code=409, detail="Email already in use")
        updates["email"] = new_email

    if not updates:
        return _user_public(user)

    users_coll.update_one({"_id": user_id}, {"$set": updates})
    updated = users_coll.find_one({"_id": user_id})
    return _user_public(updated)


@router.delete("/me")
def delete_me(user_id: CurrentUserIdDep, request: Request):
    users_coll = request.app.state.users_collection
    result = users_coll.delete_one({"_id": user_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="User not found")
    chats_collection.delete_many({"user_id": user_id})
    return {"message": "User account and related chats deleted successfully."}


@router.post("/login")
def login(body: UserLogin, request: Request):
    users_coll = request.app.state.users_collection
    email_lower = body.email.lower().strip()
    user = users_coll.find_one({"email": email_lower})
    if not user or not _verify_password(body.password, user["password_hash"]):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    uid = user["_id"]
    return {
        "access_token": create_access_token(uid),
        "refresh_token": create_refresh_token(uid),
        "token_type": "bearer",
        "user": _user_public(user),
    }


@router.post("/refresh")
def refresh_tokens(body: RefreshRequest, request: Request):
    users_coll = request.app.state.users_collection
    uid = decode_refresh_token(body.refresh_token.strip())
    user = users_coll.find_one({"_id": uid})
    if not user:
        raise HTTPException(status_code=401, detail="User no longer exists")

    return {
        "access_token": create_access_token(uid),
        "refresh_token": create_refresh_token(uid),
        "token_type": "bearer",
    }
