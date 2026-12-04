EXPLAIN ANALYZE

SELECT 
    r.recipe_id,
    r.recipe_name,
    r.source_name,
    r.source_url,
    r.servings,
    rn.quantity AS sugar_quantity, 
    n.unit
FROM recipes r
JOIN recipe_dish_types rdt ON r.recipe_id = rdt.recipe_id
JOIN dish_types dt ON rdt.dish_type_id = dt.dish_type_id
JOIN recipe_nutrients rn ON r.recipe_id = rn.recipe_id
JOIN nutrients n ON rn.nutrient_id = n.nutrient_id
WHERE rn.quantity IS NOT NULL
    AND LOWER(dt.dish_type_name) = 'desserts'
    AND LOWER(n.nutrient_name) = 'sugars'
ORDER BY COALESCE(rn.quantity, 0) ASC
LIMIT 10;