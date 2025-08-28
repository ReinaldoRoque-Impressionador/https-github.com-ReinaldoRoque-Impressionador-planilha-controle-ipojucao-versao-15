# Em um módulo utilitário, como conexao_utils.py
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from modulos.banco.database import SessionLocal  # ou o caminho correto para sua sessão



def conexao_valida():
    try:
        db = SessionLocal()
        db.execute(text("SELECT 1"))
        return True
    except SQLAlchemyError:
        return False
    finally:
        db.close()