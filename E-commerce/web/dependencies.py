from web.database import SessionalLocal
from sqlalchemy.orm import Session

def get_db():
    db=SessionalLocal()
    try:
        yield db
    finally:
        db.close()