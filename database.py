from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = 'sqlite+aiosqlite:///./test.db'

engine = create_async_engine(
    DATABASE_URL, echo=True, future=True
)

AsyncSessionLocal = sessionmaker(
    bind=engine, class_=AsyncSession,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False
    
)

Base = declarative_base()

#dependence

async def get_db():
    async with AsyncSessionLocal as session:
        yield session
