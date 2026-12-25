import os
import sys
from sqlalchemy import create_engine, Column, Integer, Float, Boolean
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class Record(Base):
    __tablename__ = 'records'
    id = Column(Integer, primary_key=True)
    dependents = Column(Integer, nullable=False)
    year = Column(Integer, nullable=False)
    union_member = Column(Boolean, nullable=False)
    ndfl_percent = Column(Float, nullable=False)
    ndfl = Column(Float, nullable=False)
    union_fee = Column(Float, nullable=False)
    total_withheld = Column(Float, nullable=False)


def db_path():
    folder = os.path.dirname(sys.executable if getattr(sys, 'frozen', False) else os.path.abspath(__file__))
    return os.path.join(folder, 'harvest.db')


engine = create_engine(f'sqlite:///{db_path()}')
Base.metadata.create_all(engine)
session = sessionmaker(bind=engine)()
