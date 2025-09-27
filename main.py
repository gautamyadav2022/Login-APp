from fastapi import FastAPI,HTTPException,Depends
from db import engine ,Base,get_db,create_table
from sqlalchemy.orm import Session
from models import Users
from schemas import userCreate , userLogin

#hashing 
from passlib.context import CryptContext
#hashing algorithm

pwd_context = CryptContext(schemes=["bcrypt"] , deprecated = "auto")
app = FastAPI()
create_table()

@app.post("/register")
def register(user:userCreate,db:Session = Depends(get_db)):

    verify_user = db.query(Users).filter(user.username == Users.userName).first()
    if verify_user :
        raise HTTPException(status_code=400, detail="use exists already")
    
    hashed_password = pwd_context.hash(user.password)

    new_user = Users(userName= user.username ,password = hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message":"user create successfully"}

@app.post("/login")

def login_user( user : userLogin , db:Session = Depends(get_db)):

    verifyUser = db.query(Users).filter(user.username == Users.userName).first()

    if verifyUser :
        print("user verified")
    else :
        raise HTTPException(status_code= 400 , detail= "user not exist")
    
    verified_password = pwd_context.verify(user.password , verifyUser.password)
    if verified_password :
       print("pasword correct")
    else:
        raise HTTPException(status_code= 400 , detail= "pasword not match")
    
    return {"message" : "use login successfully "}
