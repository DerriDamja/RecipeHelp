"""Handles recipe search and recommendation logic"""
from recipehelp import db


def search_recommendations(user_id: int) -> list[tuple]:
    return db.execute_sql_script(
        "recommend_candidates.sql",
        {"user_id": user_id},
    )


def search_high_protein_vegan() -> list[tuple]:
    return db.execute_sql_script("high_protein_vegan.sql")


def search_high_protein() -> list[tuple]:
    return db.execute_sql_script("high_protein.sql")


def search_entrees_with_ings(ingredient: str) -> list[tuple]:
    return db.execute_sql_script(
        "entrees_by_ingredient.sql",
        {"ingredient": ingredient},
    )


def search_low_sugar_desserts() -> list[tuple]:
    return db.execute_sql_script("low_sugar_desserts.sql")


def search_beverages() -> list[tuple]:
    return db.execute_sql_script("beverages.sql")
