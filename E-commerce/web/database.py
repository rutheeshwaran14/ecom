from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

sqlalchemy_url="mysql+pymysql://root:Rutheesh$@localhost:3306/ecom"
engine = create_engine(sqlalchemy_url)

SessionalLocal=sessionmaker (
    autocommit=False,
    autoflush=True,
    bind=engine
)
Base= declarative_base()
print("database.py loaded")

def get_db():
    db = SessionalLocal()
    try:
        yield db
    finally:
        db.close()