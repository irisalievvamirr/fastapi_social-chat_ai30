from .database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, SmallInteger, ForeignKey, Text, Date, Boolean
from typing import Optional, List
from datetime import date

class UserProfile(Base):
    __tablename__ = 'user_profile'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    first_name: Mapped[str|None] = mapped_column(String(32), nullable=True)
    last_name: Mapped[str|None] = mapped_column(String(32), nullable=True)
    username: Mapped[str] = mapped_column(String(32), unique=True)
    email: Mapped[str] = mapped_column(String(32), unique=True)
    age: Mapped[Optional[int]] = mapped_column(SmallInteger, default=0, nullable=True)
    phone_number: Mapped[str] = mapped_column(String, default='+996')
    profile_image: Mapped[str|None] = mapped_column(String, nullable=True)
    bio: Mapped[str|None] = mapped_column(Text, nullable=True)
    password: Mapped[str] = mapped_column(String)

    user_post: Mapped[List['Post']] = relationship('Post', back_populates='user', cascade='all, delete-orphan')
    comment_user: Mapped[List['CommentPost']] = relationship('CommentPost', back_populates='user', cascade='all, delete-orphan')
    user_story: Mapped[List['Story']] = relationship('Story', back_populates='user', cascade='all, delete-orphan')
    mark_user: Mapped[List['StoryMark']] = relationship('StoryMark', back_populates='user', cascade='all, delete-orphan')
    history_user: Mapped[List['History']] = relationship('History', back_populates='user', cascade='all, delete-orphan')
    favorite_user: Mapped[List['Favorite']] = relationship('Favorite', back_populates='user', cascade='all, delete-orphan')
    group_members: Mapped[List['Group']] = relationship('Group', back_populates='members', cascade='all, delete-orphan')
    chat_users: Mapped[List['ChatGroup']] = relationship('ChatGroup', back_populates='user', cascade='all, delete-orphan')
    refresh_owner: Mapped[List['RefreshToken']] = relationship('RefreshToken', back_populates='user', cascade='all, delete-orphan')

class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    token: Mapped[str] = mapped_column(String)

    user: Mapped['UserProfile'] = relationship('UserProfile', back_populates='refresh_owner')

class Hashtag(Base):
    __tablename__ = 'hashtag'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    hashtag_name: Mapped[str] = mapped_column(String(32))

    hashtag_post: Mapped[List['Post']] = relationship('Post', back_populates='hashtag', cascade='all, delete-orphan')

    def __str__(self):
        return self.hashtag_name

class City(Base):
    __tablename__ = 'city'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    city_name: Mapped[str] = mapped_column(String(32))
    city_url: Mapped[str|None] = mapped_column(String, nullable=True)

    city_post: Mapped[List['Post']] = relationship('Post', back_populates='city', cascade='all, delete-orphan')

    def __repr__(self):
        return self.city_name

class Post(Base):
    __tablename__ = 'post'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    text: Mapped[str|None] = mapped_column(Text, nullable=True)
    hashtag_id: Mapped[int] = mapped_column(ForeignKey('hashtag.id'))
    city_id: Mapped[int] = mapped_column(ForeignKey('city.id'))
    created_at: Mapped[date] = mapped_column(Date, default=date.today())

    user: Mapped['UserProfile'] = relationship('UserProfile', back_populates='user_post')
    hashtag: Mapped['Hashtag'] = relationship('Hashtag', back_populates='hashtag_post')
    city: Mapped['City'] = relationship('City', back_populates='city_post')

    video_post: Mapped[List['PostVideo']] = relationship('PostVideo', back_populates='post', cascade='all, delete-orphan')
    image_post: Mapped[List['PostImage']] = relationship('PostImage', back_populates='post', cascade='all, delete-orphan')
    post_comment: Mapped[List['CommentPost']] = relationship('CommentPost', back_populates='post', cascade='all, delete-orphan')
    favorite_post: Mapped[List['Favorite']] = relationship('Favorite', back_populates='post', cascade='all, delete-orphan')

class PostVideo(Base):
    __tablename__ = 'post_video'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    post_id: Mapped[int] = mapped_column(ForeignKey('post.id'))
    video: Mapped[str|None] = mapped_column(String, nullable=True)

    post: Mapped['Post'] = relationship('Post', back_populates='video_post')

class PostImage(Base):
    __tablename__ = 'post_image'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    post_id: Mapped[int] = mapped_column(ForeignKey('post.id'))
    image: Mapped[str] = mapped_column(String)

    post: Mapped['Post'] = relationship('Post', back_populates='image_post')

class CommentPost(Base):
    __tablename__ = 'comment_post'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    post_id: Mapped[int] = mapped_column(ForeignKey('post.id'))
    text: Mapped[str] = mapped_column(Text)

    user: Mapped['UserProfile'] = relationship('UserProfile', back_populates='comment_user')
    post: Mapped['Post'] = relationship('Post', back_populates='post_comment')

class Story(Base):
    __tablename__ = 'story'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    image: Mapped[str|None] = mapped_column(String, nullable=True)
    video: Mapped[str|None] = mapped_column(String, nullable=True)
    text: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[date] = mapped_column(Date, default=date.today())

    user: Mapped['UserProfile'] = relationship('UserProfile', back_populates='user_story')

    mark_stories: Mapped[List['StoryMark']] = relationship('StoryMark', back_populates='story', cascade='all, delete-orphan')
    history_story: Mapped[List['History']] = relationship('History', back_populates='story', cascade='all, delete-orphan')

class StoryMark(Base):
    __tablename__ = 'story_mark'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    story_id: Mapped[int] = mapped_column(ForeignKey('story.id'))
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))

    story: Mapped['Story'] = relationship('Story', back_populates='mark_stories')
    user: Mapped['UserProfile'] = relationship('UserProfile', back_populates='mark_user')

class History(Base):
    __tablename__ = 'history'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    story_id: Mapped[int] = mapped_column(ForeignKey('story.id'))

    user: Mapped['UserProfile'] = relationship('UserProfile', back_populates='history_user')
    story: Mapped['Story'] = relationship('Story', back_populates='history_story')


class Favorite(Base):
    __tablename__ = 'favorite'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    post_id: Mapped[int] = mapped_column(ForeignKey('post.id'))
    like: Mapped[bool] = mapped_column(Boolean, default=False)

    user: Mapped['UserProfile'] = relationship('UserProfile', back_populates='favorite_user')
    post: Mapped['Post'] = relationship('Post', back_populates='favorite_post')

class Group(Base):
    __tablename__ = 'group'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    group_name: Mapped[str] = mapped_column(String(32))
    group_image: Mapped[str] = mapped_column(String)
    members_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))

    members: Mapped['UserProfile'] = relationship('UserProfile', back_populates='group_members')

    group_chat: Mapped[List['ChatGroup']] = relationship('ChatGroup', back_populates='group', cascade='all, delete-orphan')

class ChatGroup(Base):
    __tablename__ = 'chat_group'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    group_id: Mapped[int] = mapped_column(ForeignKey('group.id'))
    image: Mapped[str|None] = mapped_column(String, nullable=True)
    video: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    voice: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    text: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[date] = mapped_column(Date, default=date.today())

    user: Mapped['UserProfile'] = relationship('UserProfile', back_populates='chat_users')
    group: Mapped['Group'] = relationship('Group', back_populates='group_chat')

class PersonalChat(Base):
    __tablename__ = 'personal_chat'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user1_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    user2_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    text: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    image: Mapped[str|None] = mapped_column(String, nullable=True)
    video: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    voice: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    created_at: Mapped[date] = mapped_column(Date, default=date.today())
