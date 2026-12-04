EXPLAIN ANALYZE

SELECT
    r.recipe_id,
    r.recipe_name,
    r.source_name,
    r.source_url,
    r.servings,
    rn.quantity AS protein_quantity,
    n.unit
FROM recipes r
JOIN recipe_nutrients rn ON r.recipe_id = rn.recipe_id
JOIN nutrients n ON rn.nutrient_id = n.nutrient_id
WHERE LOWER(n.nutrient_name) = 'protein'
ORDER BY COALESCE(rn.quantity, 0) DESC
LIMIT 10;