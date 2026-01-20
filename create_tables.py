from database import engine, Base
from models.user import User
from models.note import Note

Base.metadata.create_all(bind=engine)
