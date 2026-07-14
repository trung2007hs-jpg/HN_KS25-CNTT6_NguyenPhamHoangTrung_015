from database import Base
from sqlalchemy import Column, Integer, String

class AssetsModel(Base):
    __tablename__ = 'it_assets'
    id = Column(Integer, primary_key=True, autoincrement=True)
    asset_name = Column(String(50))
    asset_type = Column(String(20))
    assigned_to = Column(String(30))
    status = Column(String(20))