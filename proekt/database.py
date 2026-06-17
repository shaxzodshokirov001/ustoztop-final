from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# База данных будет храниться в файле ustoztop.db прямо в твоей папке
DATABASE_URL = "sqlite:///./ustoztop.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Таблица наших учебных центров
class LearningCenter(Base):
    __tablename__ = "learning_centers"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)        # Название центра
    city = Column(String, nullable=False)         # Город
    address = Column(String)                      # Адрес
    phone = Column(String)                        # Телефон
    telegram = Column(String)                     # Ссылка на телеграм
    courses = Column(String)                      # Курсы (IT, Языки)
    description = Column(Text)                    # Описание
    rating = Column(Float, default=5.0)           # Рейтинг
    is_premium = Column(Boolean, default=False)   # Топ-статус