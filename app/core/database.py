import os
from sqlmodel import create_engine, Session
from dotenv import load_dotenv

load_dotenv()

# Pegando variáveis do .env
POSTGRES_SERVER = os.getenv("POSTGRES_SERVER")
POSTGRES_PORT = os.getenv("POSTGRES_PORT")
POSTGRES_DB = os.getenv("POSTGRES_DB")
POSTGRES_USER = os.getenv("POSTGRES_USER")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")

# URL de conexão
DATABASE_URL = (
    f"postgresql+psycopg2://{POSTGRES_USER}:{POSTGRES_PASSWORD}"
    f"@{POSTGRES_SERVER}:{POSTGRES_PORT}/{POSTGRES_DB}"
)

# Engine
engine = create_engine(DATABASE_URL, echo=True)


# Dependência de sessão
def get_session():
    with Session(engine) as session:
        yield session