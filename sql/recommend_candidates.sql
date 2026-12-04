WITH
candidate_recipes AS (
    SELECT r.recipe_id
    FROM recipes r
    WHERE 
        NOT EXISTS (
            SELECT 1 FROM user_diets ud
            WHERE ud.user_id = %(user_id)s
            AND NOT EXISTS (SELECT 1 FROM recipe_diets rd WHERE rd.recipe_id = r.recipe_id AND rd.diet_id = ud.diet_id)
        )
        AND NOT EXISTS (
            SELECT 1 FROM user_health_labels uhl
            WHERE uhl.user_id = %(user_id)s
            AND NOT EXISTS (SELECT 1 FROM recipe_health_labels rhl WHERE rhl.recipe_id = r.recipe_id AND rhl.health_label_id = uhl.health_label_id)
        )
        AND NOT EXISTS (
            SELECT 1 FROM recipe_ingredients ri
            JOIN user_ingredient_preferences uip ON uip.ingredient_id = ri.ingredient_id
            WHERE uip.user_id = %(user_id)s AND uip.preference = 'EXCLUDE' AND ri.recipe_id = r.recipe_id
        )
        AND NOT EXISTS (
            SELECT 1 FROM recipe_cuisines rc
            JOIN user_cuisine_preferences ucp ON ucp.cuisine_id = rc.cuisine_id
            WHERE ucp.user_id = %(user_id)s AND ucp.preference = 'EXCLUDE' AND rc.recipe_id = r.recipe_id
        )
        AND NOT EXISTS (
            SELECT 1 FROM user_nutrition_goals g
            LEFT JOIN recipe_nutrients rn ON rn.nutrient_id = g.nutrient_id AND rn.recipe_id = r.recipe_id
            WHERE g.user_id = %(user_id)s
                AND (rn.recipe_id IS NULL
                OR (g.min_quantity IS NOT NULL AND rn.quantity < g.min_quantity)
                OR (g.max_quantity IS NOT NULL AND rn.quantity > g.max_quantity))
        )
),

scored_candidates AS (
    SELECT 
        cr.recipe_id,
        -- 3 "points" per liked ingredient in recipe
        3 * (SELECT COUNT(DISTINCT ri.ingredient_id) FROM recipe_ingredients ri 
            JOIN user_ingredient_preferences uip ON uip.ingredient_id = ri.ingredient_id
            WHERE ri.recipe_id = cr.recipe_id AND uip.user_id = %(user_id)s AND uip.preference = 'LIKE') +
        -- 2 "points" for liked cuisine in recipe
        2 * (SELECT COUNT(DISTINCT rc.cuisine_id) FROM recipe_cuisines rc 
            JOIN user_cuisine_preferences ucp ON ucp.cuisine_id = rc.cuisine_id
            WHERE rc.recipe_id = cr.recipe_id AND ucp.user_id = %(user_id)s AND ucp.preference = 'LIKE') AS recommendation_score
    FROM candidate_recipes cr
)

SELECT 
    s.recipe_id,
    r.recipe_name,
    r.source_name,
    r.source_url,
    r.servings,
    -- Aggregate recipe nutrients into JSONB
    (SELECT jsonb_object_agg(nd.nutrient_name, rn.quantity) 
        FROM recipe_nutrients rn JOIN nutrients nd ON nd.nutrient_id = rn.nutrient_id  WHERE rn.recipe_id = s.recipe_id) AS nutrition,
    s.recommendation_score
FROM scored_candidates s
JOIN recipes r ON r.recipe_id = s.recipe_id
ORDER BY s.recommendation_score DESC
LIMIT 10;