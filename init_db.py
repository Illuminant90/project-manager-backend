import asyncio
from app.db.database import engine
from app.db.base import Base
from app.models import User, Project, Task  # Импорт обязателен для регистрации моделей!

async def init_db():
    async with engine.begin() as conn:
        # Создаём все таблицы, определённые в Base
        await conn.run_sync(Base.metadata.create_all)
    print("✅ Таблицы успешно созданы!")

if __name__ == "__main__":
    asyncio.run(init_db())