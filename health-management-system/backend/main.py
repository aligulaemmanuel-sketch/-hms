from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from routes import auth, patients, appointments, ai
from app.core.database import SessionLocal, Base, engine
from app.core.security import get_password_hash
from app.models.user import User, UserRole

app = FastAPI(title="Health Management Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/auth")
app.include_router(patients.router, prefix="/patients")
app.include_router(appointments.router, prefix="/appointments")
app.include_router(ai.router, prefix="/ai")

@app.on_event("startup")
def create_default_admin():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        existing_admin = db.query(User).filter(User.email == "admin@hms.local").first()
        if not existing_admin:
            admin_user = User(
                email="admin@hms.local",
                full_name="Admin User",
                hashed_password=get_password_hash("Admin123!"),
                role=UserRole.ADMIN,
            )
            db.add(admin_user)
            db.commit()
            db.refresh(admin_user)
            print("Created default admin account: admin@hms.local / Admin123!")
    finally:
        db.close()

@app.get("/")
def root():
    return {"message": "Health Management API is running"}
