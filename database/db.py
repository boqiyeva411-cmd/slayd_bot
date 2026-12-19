from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
    AsyncSession,
)
from sqlalchemy import select, delete, func, update, text
from sqlalchemy.exc import IntegrityError

from config import config
from database.models import Base, User, RequiredChannel, SlideStat

# DB turini aniqlaymiz va engine yaratamiz
if "sqlite" in config.database_url:
    engine = create_async_engine(
        config.database_url,
        echo=False,
    )
else:
    engine = create_async_engine(
        config.database_url,
        echo=False,
        pool_size=20,        # Parallel so'rovlar uchun doimiy ulanishlar
        max_overflow=30,     # Yuklama oshganda qo'shimcha ulanishlar
        pool_timeout=30,     # So'rov kutish vaqti (sekund)
        pool_pre_ping=True,  # Uzilgan ulanishlarni avto-tekshirish
    )

async_session = async_sessionmaker(
    engine,
    expire_on_commit=False,
)


async def init_db() -> None:
    # --------------------------------------------------------
    # DATABASE TABLE'LARINI YARATISH
    # --------------------------------------------------------
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # --------------------------------------------------------
    # .ENV DAGI MAJBURIY KANALLARNI BAZAGA QO'SHISH
    # --------------------------------------------------------
    required_channels = config.required_channels

    if required_channels:
        async with async_session() as session:
            for channel in required_channels:
                result = await session.execute(
                    select(RequiredChannel).where(
                        RequiredChannel.username == channel
                    )
                )
                existing_channel = result.scalar_one_or_none()

                if existing_channel is None:
                    session.add(RequiredChannel(username=channel))

            await session.commit()

    # --------------------------------------------------------
    # BOSH-BOSHLANG'ICH STATISTIKA QATORINI YARATISH
    # --------------------------------------------------------
    async with async_session() as session:
        result = await session.execute(
            select(SlideStat).where(SlideStat.id == 1)
        )
        stat = result.scalar_one_or_none()

        if stat is None:
            session.add(SlideStat(id=1, total_slides=0))
            await session.commit()


# ---------- Foydalanuvchilar ----------


async def get_or_create_user(
    telegram_id: int,
    username: str | None,
) -> User:
    """Parallel so'rovlardagi Race Condition muammosi hal qilingan"""
    async with async_session() as session:
        result = await session.execute(
            select(User).where(User.telegram_id == telegram_id)
        )
        user = result.scalar_one_or_none()

        if user:
            return user

        try:
            user = User(
                telegram_id=telegram_id,
                username=username,
            )
            session.add(user)
            await session.commit()
            await session.refresh(user)
            return user
        except IntegrityError:
            await session.rollback()
            result = await session.execute(
                select(User).where(User.telegram_id == telegram_id)
            )
            return result.scalar_one()


async def set_user_language(
    telegram_id: int,
    lang: str,
) -> None:
    async with async_session() as session:
        result = await session.execute(
            select(User).where(User.telegram_id == telegram_id)
        )

        user = result.scalar_one_or_none()

        if user:
            user.language = lang
            await session.commit()


async def get_user_language(
    telegram_id: int,
) -> str:
    async with async_session() as session:
        result = await session.execute(
            select(User).where(User.telegram_id == telegram_id)
        )

        user = result.scalar_one_or_none()

        return user.language if user else "uz"


async def get_user_count() -> int:
    async with async_session() as session:
        result = await session.execute(select(func.count()).select_from(User))

        return result.scalar_one()


async def get_all_user_ids() -> list[int]:
    async with async_session() as session:
        result = await session.execute(select(User.telegram_id))

        return [row[0] for row in result.all()]


# ---------- Majburiy kanallar ----------


async def get_required_channels() -> list[str]:
    async with async_session() as session:
        result = await session.execute(select(RequiredChannel.username))

        return [row[0] for row in result.all()]


async def add_required_channel(
    username: str,
) -> None:
    async with async_session() as session:
        exists = await session.execute(
            select(RequiredChannel).where(
                RequiredChannel.username == username
            )
        )

        if exists.scalar_one_or_none():
            return

        session.add(RequiredChannel(username=username))

        await session.commit()


async def remove_required_channel(
    username: str,
) -> None:
    async with async_session() as session:
        await session.execute(
            delete(RequiredChannel).where(
                RequiredChannel.username == username
            )
        )

        await session.commit()


# ---------- Slaydlar Statistikasi ----------


async def add_slides_count(count: int) -> None:
    """Atomic (Xavfsiz) yangilash — bir vaqtda 100 kishi slayd yaratsa ham to'g'ri hisoblaydi"""
    async with async_session() as session:
        await session.execute(
            update(SlideStat)
            .where(SlideStat.id == 1)
            .values(total_slides=SlideStat.total_slides + count)
        )
        await session.commit()


async def get_slides_count() -> int:
    """Jami yaratilgan slaydlar sonini qaytaradi"""
    async with async_session() as session:
        result = await session.execute(
            select(SlideStat.total_slides).where(SlideStat.id == 1)
        )
        count = result.scalar_one_or_none()
        return count if count is not None else 0