from fastapi import FastAPI
from api import auth
from admin.setup import setup_admin

social_app = FastAPI(title='FastAPI Social Chat AI30')

social_app.include_router(auth.auth_router)

setup_admin(social_app)