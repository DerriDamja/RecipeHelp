WITH user_goals AS (
    SELECT
        nutrient_id,
        min_quantity,
        max_quantity
    FROM user_nutrition_goals
    WHERE user_id = %(user_id)s
)

SELECT
    r.recipe_id,
    r.recipe_name,
    r.source_name,
    r.source_url,
    r.servings,
    nutrition_data.nutrition,

    (
        SELECT COUNT(DISTINCT ri.ingredient_id)
        FROM recipe_ingredients ri
        JOIN user_ingredient_preferences uip
            ON uip.ingredient_id = ri.ingredient_id
        WHERE ri.recipe_id = r.recipe_id
            AND uip.user_id = %(user_id)s
            AND uip.preference = 'LIKE'
    ) AS liked_ingredient_matches,
    (
        SELECT COUNT(DISTINCT rc.cuisine_id)
        FROM recipe_cuisines rc
        JOIN user_cuisine_preferences ucp
            ON ucp.cuisine_id = rc.cuisine_id
        WHERE rc.recipe_id = r.recipe_id
            AND ucp.user_id = %(user_id)s
            AND ucp.preference = 'LIKE'
    ) AS liked_cuisine_matches,
    (
        3 * (
            SELECT COUNT(DISTINCT ri.ingredient_id)
            FROM recipe_ingredients ri
            JOIN user_ingredient_preferences uip
                ON uip.ingredient_id = ri.ingredient_id
            WHERE ri.recipe_id = r.recipe_id
                AND uip.user_id = %(user_id)s
                AND uip.preference = 'LIKE'
        )
        +
        2 * (
            SELECT COUNT(DISTINCT rc.cuisine_id)
            FROM recipe_cuisines rc
            JOIN user_cuisine_preferences ucp
                ON ucp.cuisine_id = rc.cuisine_id
            WHERE rc.recipe_id = r.recipe_id
                AND ucp.user_id = %(user_id)s
                AND ucp.preference = 'LIKE'
        )
    ) AS recommendation_score

FROM recipes r

LEFT JOIN LATERAL (
    SELECT
        jsonb_object_agg(
            nd.nutrient_name,
            rn.quantity
        ) AS nutrition
    FROM recipe_nutrients rn
    JOIN nutrients nd
        ON nd.nutrient_id = rn.nutrient_id
    WHERE rn.recipe_id = r.recipe_id
) nutrition_data ON TRUE

WHERE
    NOT EXISTS (
        SELECT 1
        FROM user_diets ud
        WHERE ud.user_id = %(user_id)s
            AND NOT EXISTS (
                SELECT 1
                FROM recipe_diets rd
                WHERE rd.recipe_id = r.recipe_id
                    AND rd.diet_id = ud.diet_id
          )
    )
    AND NOT EXISTS (
        SELECT 1
        FROM user_health_labels uhl
        WHERE uhl.user_id = %(user_id)s
            AND NOT EXISTS (
                SELECT 1
                FROM recipe_health_labels rhl
                WHERE rhl.recipe_id = r.recipe_id
                    AND rhl.health_label_id = uhl.health_label_id
          )
    )
    AND NOT EXISTS (
        SELECT 1
        FROM recipe_ingredients ri
        JOIN user_ingredient_preferences uip
            ON uip.ingredient_id = ri.ingredient_id
        WHERE ri.recipe_id = r.recipe_id
            AND uip.user_id = %(user_id)s
            AND uip.preference = 'EXCLUDE'
    )
    AND NOT EXISTS (
        SELECT 1
        FROM recipe_cuisines rc
        JOIN user_cuisine_preferences ucp
            ON ucp.cuisine_id = rc.cuisine_id
        WHERE rc.recipe_id = r.recipe_id
            AND ucp.user_id = %(user_id)s
            AND ucp.preference = 'EXCLUDE'
    )
    AND NOT EXISTS (
        SELECT 1
        FROM user_goals g
        LEFT JOIN recipe_nutrients rn
            ON rn.nutrient_id = g.nutrient_id
            AND rn.recipe_id = r.recipe_id
        WHERE
            rn.recipe_id IS NULL
            OR (
                g.min_quantity IS NOT NULL
                AND rn.quantity < g.min_quantity
            )
            OR (
                g.max_quantity IS NOT NULL
                AND rn.quantity > g.max_quantity
            )
    )

ORDER BY
    recommendation_score DESC,
    r.recipe_name ASC

LIMIT 3;