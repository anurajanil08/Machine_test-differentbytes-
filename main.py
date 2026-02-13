from fastapi import Depends, FastAPI
from database import Base,get_db,engine
from sqlalchemy.orm import Session
from model import user_data
from schemas import user_data

app = FastAPI()
Base.metadata.create_all(bind=engine)

@app.get("/")
def Home():
    return "home page"


@app.post('/user')

def create_user(data:user_data,db:Session=Depends(get_db)):
    new_user=data(user_data)
    db.add(new_user)
    db.commit()
    db.refreash(new_user)
    return new_user

@app.get('/user')

def get_data(db:Session=Depends(get_db)):
    return db.query.all()
