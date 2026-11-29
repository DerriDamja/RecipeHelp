"""
First-time setup script for initialization

This involves:
- Fetching & transforming recipe data
- Initializing and populating the database
- Adding database indexes
"""
from recipehelp import db, ingest


def setup_dump() -> None:
    print("[SETUP] Setting up from dump...")
    db.execute_sql_script("dump.sql")
    print("[SETUP] Successfully initialized from dump.")


def setup_ingest() -> None:
    print("[SETUP] Setting up from recipe dataset...")
    db.execute_sql_script("schema.sql")
    print("[SETUP] Successfully initialized DB tables.")
    print("[SETUP] Fetching recipe database. This may take a second...")
    df = ingest.fetch_dataset()
    print("[SETUP] Successfully fetched recipe dataset.")
    transformed = ingest.transform_dataset(df)
    print("[SETUP] Successfully transformed recipe dataset.")
    print("[SETUP] Populating database. This may take a second...")
    db.insert_bundle(transformed)
    print("[SETUP] Successfully populated DB.")
    db.execute_sql_script("indexes.sql")
    print("[SETUP] Successfully added DB indexes.")


def setup_sample_users() -> None:
    print("[SETUP] Setting up sample users...")
    db.execute_sql_script("sample_users.sql")
    print("[SETUP] Successfully added sample users")


def main(from_dump: bool = True, sample_users: bool = False) -> None:
    if from_dump:
        setup_dump()
    else:
        setup_ingest()

    if sample_users:
        setup_sample_users()

    print("[SETUP] Setup is complete.")



if __name__ == "__main__":
    main()