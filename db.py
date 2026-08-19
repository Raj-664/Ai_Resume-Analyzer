from sqlalchemy import create_engine, text
from sqlalchemy.orm import declarative_base, sessionmaker
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = (
    f"mysql+pymysql://{os.getenv('TIDB_USER')}:{os.getenv('TIDB_PASSWORD')}"
    f"@{os.getenv('TIDB_HOST')}:4000/test"
    "?ssl_ca=D:/Project/Ai_Resume%20Analyzer/certificate/isrgrootx1.pem"
)


engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

try:
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        print("✅ Connected to TiDB successfully!")
        print(result.scalar())
except Exception as e:
    print("❌ Connection Failed!")
    print(e)

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()