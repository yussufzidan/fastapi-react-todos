import os
import psycopg2
from dotenv import load_dotenv
from typing import Tuple
from contextlib import contextmanager

def load_env_variables() -> Tuple[str, str, str]:
    load_dotenv()
    
    db: str = os.getenv("db")
    db_username: str = os.getenv("db_username")
    db_password: str = os.getenv("db_password")
    
    return db, db_username, db_password

@contextmanager
def connect_db(host: str = '127.0.0.1'):
    db, db_username, db_password = load_env_variables()

    db_connection = psycopg2.connect(
        host=host,
        dbname=db,
        user=db_username,
        password=db_password
    )
    try: 
        yield db_connection
        db_connection.commit()
    except Exception as error:
        db_connection.rollback()
        raise error
    finally:
        db_connection.close()

