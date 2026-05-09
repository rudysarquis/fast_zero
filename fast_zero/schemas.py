from pydantic import BaseModel, EmailStr


class UserSchema(BaseModel):
    username: str
    email: EmailStr
    password: str


class UserPublic(BaseModel):
    id: str
    username: str
    email: EmailStr


class UserDb(UserPublic):
    id: int


class UserList(BaseModel):
    users: list[UserPublic]


class Message(BaseModel):
    message: str
