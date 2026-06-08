from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float

from app.database import Base


class Lead(Base):

    __tablename__ = "leads"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)

    company = Column(String)

    phone = Column(String)

    email = Column(String)

    source = Column(String)

    status = Column(String)

    estimated_value = Column(Float)