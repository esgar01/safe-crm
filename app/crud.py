from sqlalchemy.orm import Session

from app.models import Lead


def get_leads(db: Session):

    return db.query(Lead).all()


def create_lead(db: Session, lead):

    db.add(lead)

    db.commit()

    db.refresh(lead)

    return lead