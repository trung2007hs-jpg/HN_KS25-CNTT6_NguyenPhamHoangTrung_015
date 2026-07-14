from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

URL = 'mysql+pymysql://root:trung2007@localhost:3306/it_asset_db'

engine = create_engine(URL)
Base = declarative_base()

SesionLocal = sessionmaker(
    bind=engine,
    expire_on_commit=False,
    autoflush=False
)

def get_db():
    db = SesionLocal()
    try:
        yield db
    finally:
        db.close()