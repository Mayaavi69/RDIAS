import asyncio
import logging

from app.db.session import AsyncSessionLocal
from app.schemas.user import UserCreate
from app.services import user_service
from app.models.user import UserRole

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def init_db() -> None:
    async with AsyncSessionLocal() as db:
        user = await user_service.get_by_email(db, email="admin@example.com")
        if not user:
            user_in = UserCreate(
                email="admin@example.com",
                password="adminpassword",
                full_name="Admin User",
                role=UserRole.ADMIN.value,
            )
            user = await user_service.create(db, obj_in=user_in)
            logger.info(f"Admin user created: {user.email}")
        else:
            logger.info(f"Admin user already exists: {user.email}")

        user = await user_service.get_by_email(db, email="student@example.com")
        if not user:
            user_in = UserCreate(
                email="student@example.com",
                password="studentpassword",
                full_name="Student User",
                role=UserRole.STUDENT.value,
            )
            user = await user_service.create(db, obj_in=user_in)
            logger.info(f"Student user created: {user.email}")
        else:
            logger.info(f"Student user already exists: {user.email}")

async def main() -> None:
    logger.info("Creating initial data")
    await init_db()
    logger.info("Initial data created")

if __name__ == "__main__":
    asyncio.run(main())
