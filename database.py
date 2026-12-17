from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
#postgres passowrd supabase=munsurhallj0906

# SQLALCHEMY_DATABASE_URL = SQLALCHEMY_DATABASE_URL = 'postgresql+psycopg://postgres:0906A@localhost:5432/TodoApplicationDatabase'
# SQLALCHEMY_DATABASE_URL = SQLALCHEMY_DATABASE_URL = 'mysql+pymysql://root:0906A0906A@127.0.0.1:3306/TodoApplicationDatabase'
SQLALCHEMY_DATABASE_URL='postgresql://postgres.utxyclymeqeuhiitkcvv:[munsurhallj0906]@aws-1-ap-southeast-1.pooler.supabase.com:5432/postgres'
engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

Base = declarative_base()