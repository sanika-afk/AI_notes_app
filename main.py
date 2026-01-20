from fastapi import FastAPI
from database import engine, Base

# Import models FIRST to register them with Base before anything else
import models.note
import models.user

# Now import router (which may reference models at runtime)
from routers.notes import router

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Include routers
app.include_router(router)

@app.get("/")
def read_root():
    return {"message": "AI Chat Notes API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
