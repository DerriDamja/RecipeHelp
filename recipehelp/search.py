"""Handles recipe search and recommendation logic"""
from recipehelp import db


def search_recommendations(user_id: int) -> list[tuple]:
    res = db.execute_sql_script(
        "recommend_candidates.sql",
        {"user_id": user_id},
    )
    if not res:
        return []

    return res


def search_high_protein_vegan() -> list[tuple]:
    res = db.execute_sql_script("high_protein_vegan.sql")
    if not res:
        return []

    return res


def search_high_protein() -> list[tuple]:
    res = db.execute_sql_script("high_protein.sql")
    if not res:
        return []

    return res


def search_entrees_with_ings(ingredient: str) -> list[tuple]:
    res = db.execute_sql_script(
        "entrees_by_ingredient.sql",
        {"ingredient": ingredient},
    )
    if not res:
        return []

    return res


def search_low_sugar_desserts() -> list[tuple]:
    res = db.execute_sql_script("low_sugar_desserts.sql")
    if not res:
        return []

    return res


def search_beverages() -> list[tuple]:
    res = db.execute_sql_script("beverages.sql")
    if not res:
        return []

    return res
