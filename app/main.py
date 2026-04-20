from db import engine
from models import users
from models import Analysis_History
from models import Model_Performance
from sqlalchemy import insert, select
from sqlalchemy.exc import SQLAlchemyError

def insert_user():
   with engine.connect() as conn:
       try:
           stmt = insert(users).values(Username="salam")
           result = conn.execute(stmt)
           conn.commit()
           return result.inserted_primary_key[0]

       except SQLAlchemyError:
           conn.rollback()
           raise


def get_all_users():
   with engine.connect() as conn:
       try:
           query = select(users)
           result = conn.execute(query)

           data = [dict(row._mapping) for row in result]
           return data

       except SQLAlchemyError:
           conn.rollback()
           raise
       




def insert_Analysis_Historys():
   with engine.connect() as conn:
       try:
           stmt = insert(Analysis_History).values(Uses_id=0)
           result = conn.execute(stmt)
           conn.commit()
           return result.inserted_primary_key[0]

       except SQLAlchemyError:
           conn.rollback()
           raise


def get_all_Analysis_History():
   with engine.connect() as conn:
    try:            
           query = select(Analysis_History)
           result = conn.execute(query)

           data = [dict(row._mapping) for row in result]
           return data

    except SQLAlchemyError:
           conn.rollback()
           raise
       

def insert_Model_Performance():
   with engine.connect() as conn:
       try:
           stmt = insert(model_performance).values(model_version)
           result = conn.execute(stmt)
           conn.commit()
           return result.inserted_primary_key[0]

       except SQLAlchemyError:
           conn.rollback()
           raise


def get_all_model_performance():
   with engine.connect() as conn:
    try:            
           query = select(model_performance)
           result = conn.execute(query)

           data = [dict(row._mapping) for row in result]
           return data

    except SQLAlchemyError:
           conn.rollback()
           raise


