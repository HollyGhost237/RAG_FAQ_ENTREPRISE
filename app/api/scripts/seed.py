from sqlalchemy.orm import Session

from app.api.auth.hash import hash_password
from app.api.database import SessionLocal
from app.api.models.role import Role
from app.api.models.user import User


def seed_admin():
    db: Session = SessionLocal()

    try:
        roles = {
            "admin": "Administrateur: gere les utilisateurs et les documents",
            "directeur": "Directeur: consulte le pilotage et interroge le RAG",
            "collaborateur": "Collaborateur: interroge le RAG",
        }

        for role_name, description in roles.items():
            role = db.query(Role).filter(Role.name == role_name).first()
            if role is None:
                db.add(Role(name=role_name, description=description))

        db.commit()

        admin_role = db.query(Role).filter(Role.name == "admin").first()
        admin_user = db.query(User).filter(User.email == "admin@digiplus.com").first()

        if admin_user:
            print("Roles initialises. Admin deja existant.")
            return

        admin = User(
            first_name="Admin",
            last_name="DigiPlus",
            email="admin@digiplus.com",
            password_hash=hash_password("admin123"),
            role_id=admin_role.id,
            is_active=True,
        )

        db.add(admin)
        db.commit()

        print("Roles initialises et admin cree avec succes.")

    finally:
        db.close()


if __name__ == "__main__":
    seed_admin()
