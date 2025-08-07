from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordBearer
from fastapi.responses import RedirectResponse
from fastapi import APIRouter

import requests
from jose import jwt

from src.utils import Utils

environment = Utils.environment()
router = APIRouter(prefix="/auth", tags=["auth"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token") 

@router.get("/google/login") #Redirects to Google OAuth login
async def google_login():
    redirect_url = f"https://accounts.google.com/o/oauth2/auth?response_type=code&client_id={environment.GOOGLE_CREDENTIALS_SUMMARIES_WEBSITE_CLIENT_ID}&redirect_uri={environment.GOOGLE_CREDENTIALS_SUMMARIES_WEBSITE_REDIRECT_URI}&scope=openid%20profile%20email&access_type=offline"
    return RedirectResponse(url=redirect_url)
    
@router.get("/google") #Handles the callback from Google OAuth
async def google_auth(code: str):
    token_url = "https://accounts.google.com/o/oauth2/token"
    data = {
        "code": code,
        "client_id": environment.GOOGLE_CREDENTIALS_SUMMARIES_WEBSITE_CLIENT_ID,
        "client_secret": environment.GOOGLE_CREDENTIALS_SUMMARIES_WEBSITE_CLIENT_SECRET,
        "redirect_uri": environment.GOOGLE_CREDENTIALS_SUMMARIES_WEBSITE_REDIRECT_URI,
        "grant_type": "authorization_code",
    }
    response = requests.post(token_url, data=data)
    access_token = response.json().get("access_token")
    user_info = requests.get("https://www.googleapis.com/oauth2/v1/userinfo", headers={"Authorization": f"Bearer {access_token}"})
    return user_info.json()

@router.get("/google/token") #Endpoint to get the token from the request
async def get_token(token: str = Depends(oauth2_scheme)):
    return jwt.decode(token,environment.GOOGLE_CREDENTIALS_SUMMARIES_WEBSITE_CLIENT_SECRET, algorithms=["HS256"])