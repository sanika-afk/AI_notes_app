from sqlalchemy import Column, Integer, String, Text, ForeignKey
from database import Base

class Note(Base):
    __tablename__ = "notes"
    id = Column(Integer, primary_key=True)
    title = Column(String)
    content = Column(Text)
    user_id = Column(Integer)  # Removed ForeignKey for now
    
    def __repr__(self):
        return f"<Note(id={self.id}, title={self.title})>"
