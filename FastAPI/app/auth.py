from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel

router = APIRouter(tags=["Authentication"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

class Token(BaseModel):
    access_token: str
    token_type: str

# Mock user database
fake_users_db = {
    "admin": {
        "username": "admin",
        "hashed_password": "fakehashedpassword" # In reality, hash with passlib
    }
}

def get_current_user(token: str = Depends(oauth2_scheme)):
    # In reality, decode JWT here
    if token != "fake-super-secret-jwt-token":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return {"username": "admin"}

@router.post("/token", response_model=Token)
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):
    user = fake_users_db.get(form_data.username)
    if not user or form_data.password != "password": # Dummy check
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # In reality, generate a JWT string here
    access_token = "fake-super-secret-jwt-token"
    return {"access_token": access_token, "token_type": "bearer"}
