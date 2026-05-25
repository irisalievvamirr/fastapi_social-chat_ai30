from db.models import UserProfile, City, Hashtag
from sqladmin import ModelView

class UserProfileView(ModelView, model=UserProfile):
    column_list = [UserProfile.id, UserProfile.username, UserProfile.email]

class CityView(ModelView, model=City):
    column_list = [City.id, City.city_name]

class HashtagView(ModelView, model=Hashtag):
    column_list = [Hashtag.id, Hashtag.hashtag_name]