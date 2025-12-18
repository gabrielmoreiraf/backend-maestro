from pydantic import BaseModel, EmailStr

class RegisterRequest(BaseModel):
    email: EmailStr
    senha: str
    nome: str
    telefone: str
    documento: str
    dataNascimento: str | None = None


class LoginRequest(BaseModel):
    email: EmailStr
    password: str
