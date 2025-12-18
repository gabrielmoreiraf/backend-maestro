from fastapi.middleware.cors import CORSMiddleware

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import Base, engine, SessionLocal
from app.models import User
from app.schemas import RegisterRequest, LoginRequest
from app.auth import hash_password, verify_password

app = FastAPI()

Base.metadata.create_all(bind=engine)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vite
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ===== DEPENDENCY =====
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ===== REGISTER =====
@app.post("/register")
def register(data: RegisterRequest, db: Session = Depends(get_db)):
    user_exists = db.query(User).filter(User.email == data.email).first()
    if user_exists:
        raise HTTPException(status_code=400, detail="Email já cadastrado")

    new_user = User(
        email=data.email,
        senha=hash_password(data.senha),
        nome=data.nome,
        telefone=data.telefone,
        documento=data.documento,
        data_nascimento=data.dataNascimento,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "Usuário cadastrado com sucesso",
        "user_id": new_user.id
    }


# ===== LOGIN =====
@app.post("/login")
def login(data: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()

    if not user or not verify_password(data.password, user.senha):
        raise HTTPException(status_code=401, detail="Email ou senha inválidos")

    return {
        "message": "Login realizado com sucesso",
        "user_id": user.id
    }
