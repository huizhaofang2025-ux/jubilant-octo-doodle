from datetime import date

from app import db


class House(db.Model):
    __tablename__ = "houses"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    address = db.Column(db.String(200), nullable=False)
    area = db.Column(db.Float, nullable=False)
    monthly_rent = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default="空置", nullable=False)

    contracts = db.relationship("Contract", back_populates="house", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<House {self.name}>"


class Tenant(db.Model):
    __tablename__ = "tenants"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    id_number = db.Column(db.String(30), nullable=False, unique=True)

    contracts = db.relationship("Contract", back_populates="tenant", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Tenant {self.name}>"


class Contract(db.Model):
    __tablename__ = "contracts"

    id = db.Column(db.Integer, primary_key=True)
    house_id = db.Column(db.Integer, db.ForeignKey("houses.id"), nullable=False)
    tenant_id = db.Column(db.Integer, db.ForeignKey("tenants.id"), nullable=False)
    start_date = db.Column(db.Date, nullable=False, default=date.today)
    end_date = db.Column(db.Date, nullable=False)
    monthly_rent = db.Column(db.Float, nullable=False)

    house = db.relationship("House", back_populates="contracts")
    tenant = db.relationship("Tenant", back_populates="contracts")

    def __repr__(self):
        return f"<Contract {self.id}>"
