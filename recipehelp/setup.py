"""
First-time setup script for initialization

This involves:
- Fetching & transforming recipe data
- Initializing and populating the database
- Adding database indexes
"""
from recipehelp import db, ingest, users


def setup_ingest() -> None:
    print("[SETUP] Setting up from recipe dataset...")
    db.execute_sql_script("schema.sql", fetch_res=False)
    print("[SETUP] Successfully initialized DB tables.")
    print("[SETUP] Fetching recipe database. This may take a second...")
    df = ingest.fetch_dataset()
    print("[SETUP] Successfully fetched recipe dataset.")
    transformed = ingest.transform_dataset(df)
    print("[SETUP] Successfully transformed recipe dataset.")
    print("[SETUP] Populating database. This may take a second...")
    db.insert_bundle(transformed)
    print("[SETUP] Successfully populated DB.")


def setup_sample_users() -> None:
    print("[SETUP] Setting up sample users...")
    users.add_sample_users()
    print("[SETUP] Successfully added sample users")


def setup_indexes() -> None:
    print("[SETUP] Setting up DB indexes...")
    db.execute_sql_script("indexes.sql", fetch_res=False)
    print("[SETUP] Successfully added DB indexes.")


def main(sample_users: bool = False, add_indexes: bool = True) -> None:
    setup_ingest()

    if sample_users:
        setup_sample_users()

    if add_indexes:
        setup_indexes()

    print("[SETUP] Setup is complete.")



if __name__ == "__main__":
    main()