# models.py
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Text
from sqlalchemy.orm import declarative_base, sessionmaker
import datetime

Base = declarative_base()

class UnifiedRecord(Base):
    __tablename__ = 'unified_records'

    id = Column(Integer, primary_key=True, autoincrement=True)
    source_type = Column(String, nullable=False)  # 'items' or 'orders'
    # ASSIGNMENT CHANGE (Module 6): sku_id is stored as a String, not an
    # Integer, in BOTH models -- items and orders. This single unified model
    # holds both source_type='items' and source_type='orders' records, so
    # both kinds of record store sku_id as a string such as "SPTBG-1".
    # The source API still sends sku_id as an integer; the conversion to
    # "SPTBG-<id>" happens in etl_core.py during transformation, before
    # the record is saved here. If an old etl_staging.db from the
    # Integer version exists, delete/rename it before running, or SQLite
    # will keep the old Integer column definition.
    sku_id = Column(String, nullable=True)
    sku_name = Column(String)
    quantity = Column(Integer, default=0)
    unit_price = Column(Float)
    total_price = Column(Float)
    currency = Column(String, default='USD')
    status = Column(String, default='pending')
    transaction_date = Column(DateTime)
    raw_payload_hash = Column(Text)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

# Create the SQLite database file
engine = create_engine('sqlite:///etl_staging.db', echo=False)
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
