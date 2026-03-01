from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///./database.db"#banco de dados, utilizando SQLite porque é mais simples

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})#conexão com o banco
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)#sessão

Base = declarative_base()#cria datbase pras tabelas

