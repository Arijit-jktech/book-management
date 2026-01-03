from sqlalchemy.future import select
from db.models.users import User

async def create_user(db, request):
    user = User(
        username=request.username,
        email=request.email,
        password=request.password
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user


async def get_all_users(db):
    result = await db.execute(select(User))
    return result.scalars().all()


async def get_user(db, id: int):
    result = await db.execute(select(User).where(User.id == id))
    return result.scalar_one_or_none()


async def update_user(db, id: int, request):
    result = await db.execute(select(User).where(User.id == id))
    user = result.scalar_one()
    user.username = request.username
    user.email = request.email
    await db.commit()
    return user


async def delete_user(db, id: int):
    result = await db.execute(select(User).where(User.id == id))
    user = result.scalar_one()
    await db.delete(user)
    await db.commit()
    return {"detail": "User deleted"}
