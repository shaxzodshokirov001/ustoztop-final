from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles  # <-- Добавили это
from fastapi.responses import FileResponse  # <-- Добавили это
from sqlalchemy.orm import Session
import database
import os  # <-- Добавили это


app = FastAPI(title="UstozTop API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Пересоздаем базу данных при каждом запуске (очистка от старых дублей)
database.Base.metadata.drop_all(bind=database.engine)
database.Base.metadata.create_all(bind=database.engine)

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# АВТО-ЗАПОЛНЕНИЕ: База сама запишет тестовые данные при старте сервера
db = database.SessionLocal()
try:
    centers = [
        # Твои кампусы в Бухаре
        database.LearningCenter(
            title="Addastra (campus 1)",
            city="Бухарская область",
            address="Бухара проспект Алишера Наваи 220",
            phone="+998553065060",
            telegram="https://t.me/ad_astra_admin",
            courses="Английский язык, IELTS, SAT",
            description="Курсы иностранных языков. Помогаем успешно получить сертификаты CEFR, IELTS, SAT.",
            rating=4.9,
            is_premium=True
        ),
        database.LearningCenter(
            title="Addastra (campus 2)",
            city="Бухарская область",
            address="Бухара, 4-й проезд улицы Каюма Муртазоева",
            phone="+998553065060",
            telegram="https://t.me/ad_astra_admin2",
            courses="Английский язык, IELTS, SAT",
            description="Второй филиал современного учебного центра Addastra в Бухаре. Интенсивная подготовка к экзаменам.",
            rating=5.0,
            is_premium=True
        ),
        # Демо-центр в Ташкенте (для проверки IT-курсов и дизайна)
        database.LearningCenter(
            title="Najot Ta'lim",
            city="Ташкент",
            address="Чиланзар, 9-й квартал",
            phone="+998712000000",
            telegram="https://t.me/najottalim",
            courses="IT-курсы, Дизайн",
            description="Крупный центр по подготовке веб-разработчиков, 3D-моделлеров и графических дизайнеров.",
            rating=4.8,
            is_premium=True
        ),
        # Демо-центр в Самарканде (для проверки Математики и Физики)
        database.LearningCenter(
            title="Registan Academy",
            city="Самаркандская область",
            address="Самарканд, ул. Мустакиллик 45",
            phone="+998933001122",
            telegram="https://t.me/registansam",
            courses="Математика, Физика, Русский язык",
            description="Профессиональная подготовка к сдаче экзаменов в лучшие вузы страны и мира.",
            rating=4.7,
            is_premium=False
        )
    ]
    
    for center in centers:
        db.add(center)
    db.commit()
finally:
    db.close()


@app.get("/centers")
def get_all_centers(db: Session = Depends(get_db)):
    return db.query(database.LearningCenter).all()
    
 # Подключаем папку со статикой (нашим дизайном)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Теперь при заходе на главный адрес будет открываться наш сайт с фильтрами!
@app.get("/")
def home():
    return FileResponse(os.path.join("static", "index.html"))