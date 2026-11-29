"""Handles recipe recommendation logic and candidate selection"""
from recipehelp import db

def recommend_by_user_pref(user_id: int) -> list[tuple]:
    return db.execute_sql_script(
        "recommend_candidates.sql",
        {"user_id": user_id},
    )