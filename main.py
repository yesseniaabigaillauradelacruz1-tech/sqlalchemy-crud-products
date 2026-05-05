from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class Product(Base):
    __tablename__ = 'products'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    stock = Column(Integer, default=0)

    def __repr__(self):
        return f"<Product(id={self.id}, name='{self.name}', price={self.price}, stock={self.stock})>"

engine = create_engine('sqlite:///products.db', echo=False)
Session = sessionmaker(bind=engine)
session = Session()

Base.metadata.create_all(engine)

# --- CRUD ---

def create_product(name, price, stock=0):
    product = Product(name=name, price=price, stock=stock)
    session.add(product)
    session.commit()
    print("Creado:", product)

def get_products():
    products = session.query(Product).all()
    for p in products:
        print(p)

def update_product(id, name=None, price=None, stock=None):
    product = session.query(Product).filter_by(id=id).first()
    if product:
        if name:
            product.name = name
        if price:
            product.price = price
        if stock is not None:
            product.stock = stock
        session.commit()
        print("Actualizado:", product)

def delete_product(id):
    product = session.query(Product).filter_by(id=id).first()
    if product:
        session.delete(product)
        session.commit()
        print("Eliminado")

# --- PRUEBAS ---
create_product("Laptop", 1200, 5)
create_product("Mouse", 25)

get_products()

update_product(1, price=1100)

delete_product(2)

get_products()
