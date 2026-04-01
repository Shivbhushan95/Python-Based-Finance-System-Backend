from .database import SessionLocal, Base, engine
from .models import User
from .auth import hash_password

Base.metadata.create_all(bind=engine)
db = SessionLocal()

users = [
    ("Admin", "admin@finance.com", "admin123", "admin"),
    ("Analyst", "analyst@finance.com", "analyst123", "analyst"),
    ("Viewer", "viewer@finance.com", "viewer123", "viewer"),
]

for name, email, pwd, role in users:
    if not db.query(User).filter(User.email == email).first():
        db.add(User(name=name, email=email, password=hash_password(pwd), role=role))

db.commit()
db.close()
print("Seed users created successfully!")
