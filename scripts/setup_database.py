from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.database.database_service import (
    initialize_database,
    ingest_dataset,
)
from src.database.schema_manager import create_database_tables

def main():
    engine = initialize_database()

    # Create database tables
    create_database_tables(engine)

    # Load cleaned dataset
    inserted_records = ingest_dataset(engine)

    print(
        f"Database setup completed successfully. "
        f"Records inserted: {inserted_records}"
    )

    engine.dispose()

if __name__ == "__main__":
    main()