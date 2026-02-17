from src.repositories.sql_unit_of_work import SQLUnitOfWork

def get_uow():
    return SQLUnitOfWork()
