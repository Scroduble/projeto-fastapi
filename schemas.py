from pydantic import BaseModel
from typing import Optional

#Perfil
class Perfil(BaseModel):
    perfil_nome: str

class PerfilResponse(BaseModel):
    id: int
    perfil_nome: str

    class Config:
        from_attributes = True

#Usuario
class UsuarioCreate(BaseModel):
    nome: str
    email: str
    senha: str
    perfil: Perfil

class UsuarioResponse(BaseModel):
    id: int
    nome: str
    email: str
    perfil: Optional[PerfilResponse]

    class Config:
        from_attributes = True