from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from database import get_db, Base, engine
import models
import schemas

app = FastAPI()

@app.on_event('startup')
async def statup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.post('/users', response_model=schemas.UserResponse)
async def create_user(user:schemas.UserCreate, db:AsyncSession=Depends(get_db)):
    new_user = models.User(**user.model_dump())
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user

@app.get('/users', response_model=list[schemas.UserResponse])
async def get_users(db: AsyncSession=Depends(get_db)):
    result = await db.execute(select(models.User))
    return result.scalars().all()