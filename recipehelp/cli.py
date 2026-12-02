"""Handles CLI interactions"""
import typer
from recipehelp import db, search, setup, users


def _make_id_add_list(map: dict[str, int], add_list: list[str]) -> list[int]:
    id_add_list = []
    for item in add_list:
        try:
            id_add_list.append(map[item])
        except KeyError:
            typer.echo(f"{item} could not be added. Check the list of available options.")
    return id_add_list


def _prompt_input_list(message: str) -> list[str]:
    add_list = typer.prompt(message, default=[])
    add_list = [item.strip() for item in add_list.split(',')]
    return add_list


app = typer.Typer()
recipe_app = typer.Typer(
    help="CLI for the RecipeHelp recipe recommendation system.",
    no_args_is_help=True,
)
user_app = typer.Typer(
    name="user",
    help="CLI for managing users in RecipeHelp.",
    no_args_is_help=True,
)
testing_app = typer.Typer(
    name="test",
    help="CLI for testing and analyzing RecipeHelp",
    no_args_is_help=True,
)
app.add_typer(recipe_app)
app.add_typer(user_app)
app.add_typer(testing_app)


# Main Commands
@recipe_app.command("setup")
def app_setup(sample_users: bool = False, add_indexes: bool = True) -> None:
    setup.main(sample_users, add_indexes)


@recipe_app.command("recommend")
def recommend_recipes(email: str, nutrition_breakdown: bool = False, show_score: bool = False) -> None:
    user_id = users.get_id_by_email(email)
    recipes = search.search_recommendations(user_id)
    if not recipes:
        typer.echo("No matching recipes found.")
        return

    for i, recipe in enumerate(recipes):
        (
            recipe_id,
            recipe_name,
            source_name,
            source_url,
            servings,
            nutrients,
            recommendation_score,
        ) = recipe

        typer.echo(f"\nRecommendation {i+1}: {recipe_name}")
        typer.echo(f"This recipe serves {float(servings):.1f} people")
        typer.echo(f"This recipe is from {source_name}. Explore it at:")
        typer.echo(f"{source_url}")
        if show_score:
            typer.echo(f"Recommendation Score: {recommendation_score}")

        if not isinstance(nutrients, dict):
            continue

        if not nutrition_breakdown:
            continue

        typer.echo(f"Nutrition Breakdown:")
        for nutrient, quantity in nutrients.items():
            if not quantity:
                continue
            typer.echo(f"{nutrient}: {quantity:.3f}")


@recipe_app.command("protein")
def search_protein() -> None:
    recipes = search.search_high_protein()

    for i, recipe in enumerate(recipes):
        (
            recipe_id,
            recipe_name,
            source_name,
            source_url,
            servings,
            protein_quantity,
            unit,
        ) = recipe

        typer.echo(f"\nRecipe {i+1}: {recipe_name}")
        typer.echo(f"This recipe serves {float(servings):.1f} people")
        typer.echo(f"This recipe is from {source_name}. Explore it at:")
        typer.echo(f"{source_url}")
        typer.echo(f"This recipe contains {protein_quantity} {unit} of protein")


@recipe_app.command("vegan protein")
def search_vegan_protein() -> None:
    recipes = search.search_high_protein_vegan()

    for i, recipe in enumerate(recipes):
        (
            recipe_id,
            recipe_name,
            source_name,
            source_url,
            servings,
            protein_quantity,
            unit,
        ) = recipe

        typer.echo(f"\nRecipe {i+1}: {recipe_name}")
        typer.echo(f"This recipe serves {float(servings):.1f} people")
        typer.echo(f"This recipe is from {source_name}. Explore it at:")
        typer.echo(f"{source_url}")
        typer.echo(f"This recipe contains {protein_quantity} {unit} of protein")


@recipe_app.command("entree")
def search_entree_with_ing(ingredient: str) -> None:
    recipes = search.search_entrees_with_ings(ingredient)

    for i, recipe in enumerate(recipes):
        (
            recipe_id,
            recipe_name,
            source_name,
            source_url,
            servings,
        ) = recipe

        typer.echo(f"\nRecipe {i+1}: {recipe_name}")
        typer.echo(f"This recipe serves {float(servings):.1f} people")
        typer.echo(f"This recipe is from {source_name}. Explore it at:")
        typer.echo(f"{source_url}")


@recipe_app.command("desserts")
def search_low_sugar_desserts() -> None:
    recipes = search.search_low_sugar_desserts()

    for i, recipe in enumerate(recipes):
        (
            recipe_id,
            recipe_name,
            source_name,
            source_url,
            servings,
            sugar_quantity,
            unit,
        ) = recipe

        typer.echo(f"\nRecipe {i+1}: {recipe_name}")
        typer.echo(f"This recipe serves {float(servings):.1f} people")
        typer.echo(f"This recipe is from {source_name}. Explore it at:")
        typer.echo(f"{source_url}")
        typer.echo(f"This recipe contains {sugar_quantity} {unit} of sugar.")


@recipe_app.command("beverages")
def search_beverages() -> None:
    recipes = search.search_beverages()

    for i, recipe in enumerate(recipes):
        (
            recipe_id,
            recipe_name,
            source_name,
            source_url,
            servings,
        ) = recipe

        typer.echo(f"\nRecipe {i+1}: {recipe_name}")
        typer.echo(f"This recipe serves {float(servings):.1f} people")
        typer.echo(f"This recipe is from {source_name}. Explore it at:")
        typer.echo(f"{source_url}")


# User Commands
@user_app.command("create")
def add_user() -> None:
    typer.echo("-- Create a new user --\n")
    email: str = typer.prompt("Email Address")
    display_name: str = typer.prompt("Display Name")

    if not typer.confirm(
        f"Create user {display_name} ({email})?"
    ):
        raise typer.Abort()

    try:
        user_id = users.add_user(
            email,
            display_name,
        )
        typer.echo(f"Created new user {display_name} ({email})")
    except ValueError as e:
        typer.echo(f"Issue: {e}")


@user_app.command("diet")
def add_user_diet(email: str) -> None:
    typer.echo("-- Add your diets --")
    diets = db.get_property_map("diets", "diet_id", "diet_name")
    typer.echo("Options:")
    for diet in diets:
        typer.echo(diet)

    add_list = _prompt_input_list("Diets to add (comma-separate)")
    diet_ids = _make_id_add_list(diets, add_list)

    try:
        user_id = users.get_id_by_email(email)
        users.add_user_diets(user_id, diet_ids)
    except ValueError as e:
        typer.echo(f"Issue: {e}")


@user_app.command("health")
def add_user_health_label(email: str) -> None:
    typer.echo("-- Add your health labels --")
    health_labels = db.get_property_map(
        "health_labels",
        "health_label_id",
        "health_label_name",
    )
    typer.echo("Options:")
    for label in health_labels:
        typer.echo(label)

    add_list = _prompt_input_list("Health labels to add (comma-separate)")
    label_ids = _make_id_add_list(health_labels, add_list)

    try:
        user_id = users.get_id_by_email(email)
        users.add_user_health_labels(user_id, label_ids)
    except ValueError as e:
        typer.echo(f"Issue: {e}")


@user_app.command("cuisine")
def add_user_cuisine_pref(email: str) -> None:
    typer.echo("-- Add a cuisine preference --")
    cuisines = db.get_property_map(
        "cuisines",
        "cuisine_id",
        "cuisine_name",
    )
    typer.echo("\nCuisine Options:")
    for cuisine in cuisines:
        typer.echo(cuisine)
    cuisine = typer.prompt("Pick a Cuisine").lower()
    try:
        cuisine_id = cuisines[cuisine]
    except KeyError:
        typer.echo("That cuisine does not exist")
        return

    typer.echo("Preference Options:")
    for pref in users.UserPreference:
        typer.echo(pref)
    preference = typer.prompt("Pick a preference").upper()

    try:
        user_id = users.get_id_by_email(email)
        users.add_user_cuisine_pref(user_id, cuisine_id, preference)
    except ValueError as e:
        typer.echo(f"Issue: {e}")


@user_app.command("ingredient")
def add_user_ingredient_pref(email: str) -> None:
    typer.echo("-- Add an ingredient preference --")
    ingredients = db.get_property_map(
        "ingredients",
        "ingredient_id",
        "ingredient_name",
    )
    typer.echo("\nIngredient Options:")
    for ingredient in ingredients:
        typer.echo(ingredient)
    ingredient = typer.prompt("Pick an Ingredient").lower()
    try:
        ingredient_id = ingredients[ingredient]
    except KeyError:
        typer.echo("That ingredient does not exist")
        return

    typer.echo("Preference Options:")
    for pref in users.UserPreference:
        typer.echo(pref)
    preference = typer.prompt("Pick a preference").upper()

    try:
        user_id = users.get_id_by_email(email)
        users.add_user_ingredient_pref(user_id, ingredient_id, preference)
    except ValueError as e:
        typer.echo(f"Issue: {e}")


@user_app.command("nutrition")
def add_user_nutrition_goal(email: str) -> None:
    typer.echo("-- Add a nutrition goal --")
    nutrients = db.get_property_map(
        "nutrients",
        "nutrient_id",
        "nutrient_name",
    )
    typer.echo("Nutrient Options:")
    for nutrient in nutrients:
        typer.echo(nutrient)
    nutrient = typer.prompt("Pick a Nutrient")
    try:
        nutrient_id = nutrients[nutrient]
    except KeyError:
        typer.echo("That nutrient does not exist")
        return

    min_quantity = typer.prompt("Enter a minimum quantity bound", type=float)
    max_quantity = typer.prompt("Enter a maximum quantity bound", type=float)

    try:
        user_id = users.get_id_by_email(email)
        users.add_user_nutrition_goal(
            user_id,
            nutrient_id,
            min_quantity,
            max_quantity
        )
    except ValueError as e:
        typer.echo(f"Issue: {e}")


@user_app.command("rundown")
def user_rundown(email: str) -> None:
    typer.echo(f"-- User Rundown: {email} --")
    user_id = users.get_id_by_email(email)
    user_data = users.get_user_rundown(user_id)
    for property, property_list in user_data.items():
        typer.echo(f"{property}:")
        if len(property_list) <= 0:
            typer.echo("Empty")
            continue
        for item in property_list:
            if isinstance(item, tuple):
                if not item:
                    continue
                main_item, *sub_items = item
                typer.echo(f"- {main_item} ({", ".join(map(str, sub_items))})")
            else:
                typer.echo(f"- {item}")


# Testing Commands
@testing_app.command("users")
def add_sample_users() -> None:
    if not typer.confirm("Are you sure you would like to add sample users?"):
       raise typer.Abort()

    users.add_sample_users()
    typer.echo("Successfully added sample users!")


def main() -> None:
    app()


if __name__ == "__main__":
    main()