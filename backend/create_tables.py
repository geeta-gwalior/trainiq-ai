from app.db.session import Base, engine
from app.models.user import Company, User

Base.metadata.create_all(bind=engine)
print("Tables created successfully.")