EPXLAIN ANALYZE

SELECT DISTINCT
    r.recipe_id,
    r.recipe_name,
    r.source_name,
    r.source_url,
    r.servings
FROM recipes r
JOIN recipe_dish_types rdt ON r.recipe_id = rdt.recipe_id
JOIN dish_types dt ON rdt.dish_type_id = dt.dish_type_id
WHERE LOWER(dt.dish_type_name) IN ('beverage', 'alcohol cocktail')
LIMIT 10;