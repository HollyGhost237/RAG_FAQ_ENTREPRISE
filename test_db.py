from app.api.api.database import engine
from app.api.models.user import User
from app.api.api.database import Base

Base.metadata.create_all(bind=engine)

print("Tables créées avec succès.")