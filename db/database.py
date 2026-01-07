import os
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession 
from sqlalchemy.orm import sessionmaker, declarative_base 
from sqlalchemy.exc import SQLAlchemyError 
from fastapi import HTTPException 
import logging 

# Configure logging 
logging.basicConfig(level=logging.INFO) 
logger = logging.getLogger(__name__)

os.environ.pop("DATABASE_URL", None)
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
#print(DATABASE_URL)

engine = create_async_engine(DATABASE_URL, echo=True,pool_pre_ping=True)

AsyncSessionLocal = sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)

Base = declarative_base()

async def get_db():
    try:
        async with AsyncSessionLocal() as session:
            yield session
    except SQLAlchemyError as e:
        logger.error(f"Database session error: {e}")
        raise HTTPException(status_code=500, detail="Database session could not be created")


async def init_db():
    try:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        logger.info("Database initialized successfully")
    except SQLAlchemyError as e:
        logger.error(f"Database initialization error: {e}")
        raise RuntimeError("Failed to initialize database schema")

