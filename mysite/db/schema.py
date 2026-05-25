from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date

class RegisterSchema(BaseModel):
    first_name: str|None
    last_name: str|None
    username: str
    phone_number: str
    email: EmailStr
    password: str

class LoginSchema(BaseModel):
    username: str
    password: str

class UserProfileSchema(BaseModel):
    first_name: str|None
    last_name: str|None
    username: str
    age: int|None
    phone_number: str
    bio: str |None
    email: EmailStr
    profile_image: Optional[str]

class HashtagSchema(BaseModel):
    hashtag_name: str

class CitySchema(BaseModel):
    city_name: str
    city_url: str | None

class PostSchema(BaseModel):
    user_id: int
    text: str|None
    hashtag_id: int
    city_id: int
    created_at: date

class PostVideoSchema(BaseModel):
    post_id: int
    video: str|None

class PostImageSchema(BaseModel):
    post_id: int
    image: Optional[str]

class CommentPostSchema(BaseModel):
    user_id: int
    post_id: int
    text: str

class StorySchema(BaseModel):
    user_id: int
    image: str|None
    video: str  |None
    text: str|None
    created_at: date

class StoryMarkSchema(BaseModel):
    story_id: int
    user_id: int

class HistorySchema(BaseModel):
    user_id: int
    story_id: int

class FollowingSchema(BaseModel):
    follower_id: int
    following_id: int

class FavoriteSchema(BaseModel):
    user_id: int
    post_id: int
    like: bool

class GroupSchema(BaseModel):
    group_name: str
    group_image: str|None
    members_id: int

class ChatGroupSchema(BaseModel):
    user_id: int
    group_id: int
    image: Optional[str]
    video: Optional[str]
    voice: Optional[str]
    text: str|None
    created_at: date

class PersonalChatSchema(BaseModel):
    user1_id: int
    user2_id: int
    text: str | None
    image: Optional[str]
    video: Optional[str]
    voice: Optional[str]
    created_at: date