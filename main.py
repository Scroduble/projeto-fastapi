from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine, Base, SessionLocal
import models
import schemas

app = FastAPI()

Base.metadata.create_all(bind=engine)

#Sessão do banco
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


#Criar usuário
@app.post("/usuarios/", response_model=schemas.UsuarioResponse)
def criar_usuario(usuario: schemas.UsuarioCreate, db: Session = Depends(get_db)):

    #Verificar email duplicado
    if db.query(models.Usuario).filter(models.Usuario.email == usuario.email).first():
        raise HTTPException(status_code=400, detail="Email já cadastrado")

    novo_usuario = models.Usuario(
        nome=usuario.nome,
        email=usuario.email,
        senha=usuario.senha
    )

    db.add(novo_usuario)
    db.commit()
    db.refresh(novo_usuario)

    novo_perfil = models.Perfil(
        perfil_nome=usuario.perfil.perfil_nome,
        usuario_id=novo_usuario.id
    )

    db.add(novo_perfil)
    db.commit()

    return novo_usuario

#Listar
@app.get("/usuarios/", response_model=list[schemas.UsuarioResponse])
def listar_usuarios(db: Session = Depends(get_db)):
    return db.query(models.Usuario).all()


#Buscar
@app.get("/usuarios/{usuario_id}", response_model=schemas.UsuarioResponse)
def buscar_usuario(usuario_id: int, db: Session = Depends(get_db)):
    usuario = db.query(models.Usuario).filter(models.Usuario.id == usuario_id).first()

    if not usuario:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    return usuario

#Update
@app.put("/usuarios/{usuario_id}", response_model=schemas.UsuarioResponse)
def atualizar_usuario(usuario_id: int, usuario: schemas.UsuarioCreate, db: Session = Depends(get_db)):

    usuario_existente = db.query(models.Usuario).filter(models.Usuario.id == usuario_id).first()

    if not usuario_existente:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    usuario_existente.nome = usuario.nome
    usuario_existente.email = usuario.email
    usuario_existente.senha = usuario.senha

    if usuario_existente.perfil:
        usuario_existente.perfil.perfil_nome = usuario.perfil.perfil_nome

    db.commit()
    db.refresh(usuario_existente)

    return usuario_existente

#Deletar
@app.delete("/usuarios/{usuario_id}")
def deletar_usuario(usuario_id: int, db: Session = Depends(get_db)):
    usuario = db.query(models.Usuario).filter(models.Usuario.id == usuario_id).first()

    if not usuario:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    db.delete(usuario)
    db.commit()

    return {"mensagem": "Usuário deletado"}