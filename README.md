Projeto: CRUD de Usuário com Perfil – FastAPI
Aluno: Gabryel Mariano da Silva 2320877

Este projeto foi desenvolvido como parte da atividade prática de estudo de ORMs.
O sistema consiste em um CRUD completo de Usuário com relacionamento 1:1 com Perfil, utilizando FastAPI e SQLAlchemy como ORM.

Tecnologias Utilizadas
•	Python – Versão 3.13.3
•	FastAPI – Framework para criação de API
•	SQLAlchemy –Versão 2.0.47 (ORM)
•	SQLite – Banco de dados relacional
•	Uvicorn – Servidor para execução

Foi utilizado ORM (Object Relational Mapper), especificamente o SQLAlchemy, para mapear objetos Python para tabelas do banco de dados relacional, permitindo manipulação de dados sem necessidade de escrever SQL manualmente.

Banco Utilizado: SQLite – arquivo gerado automaticamente: database.db

Funcionalidades Implementadas
-CRUD completo de Usuário
-Relacionamento 1:1 (Usuário → Perfil)
-Criação de usuário com perfil simultaneamente
-Validação de email duplicado
-Listagem de usuário trazendo dados do perfil

EXECUÇÃO 

Clonar
git clone REPOSITORIO
cd nome-da-pasta-destino

Criar ambiente virtual
python -m venv venv
venv\Scripts\activate

Instalar Dependências
pip install fastapi uvicorn sqlalchemy

Executar servidor
python -m uvicorn main:app –reload

Acessar SWAGER
Copie e abra no navegador: http://127.0.0.1:8000/docs
