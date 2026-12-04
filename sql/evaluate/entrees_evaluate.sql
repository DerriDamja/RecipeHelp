EXPLAIN ANALYZE

SELECT
    r.recipe_id,
    r.recipe_name,
    r.source_name,
    r.source_url,
    r.servings
FROM recipes r
JOIN recipe_dish_types rdt ON r.recipe_id = rdt.recipe_id
JOIN dish_types dt ON rdt.dish_type_id = dt.dish_type_id
JOIN recipe_ingredients ri ON r.recipe_id = ri.recipe_id
JOIN ingredients i ON ri.ingredient_id = i.ingredient_id
WHERE LOWER(dt.dish_type_name) = 'main course'
    AND LOWER(i.ingredient_name) = 'water';