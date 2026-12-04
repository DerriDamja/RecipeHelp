-- Recipe Properties --
CREATE INDEX recipe_ingredients_ingredient ON recipe_ingredients(ingredient_id, recipe_id);
CREATE INDEX recipe_diets_diet ON recipe_diets(diet_id, recipe_id);
CREATE INDEX recipe_health_labels_label ON recipe_health_labels(health_label_id, recipe_id);
CREATE INDEX recipe_cautions_caution ON recipe_cautions(caution_id, recipe_id);
CREATE INDEX recipe_cuisines_cuisine ON recipe_cuisines(cuisine_id, recipe_id);
CREATE INDEX recipe_meal_types_meal_type ON recipe_meal_types(meal_type_id, recipe_id);
CREATE INDEX recipe_dish_types_dish_type ON recipe_dish_types(dish_type_id, recipe_id);

-- Nutrients --
CREATE INDEX recipe_nutrients_nutrient_qty ON recipe_nutrients(nutrient_id, quantity, recipe_id);

-- User Preferences --
CREATE INDEX idx_user_ingredient_pref_lookup 
ON user_ingredient_preferences(user_id, preference, ingredient_id);

CREATE INDEX idx_user_cuisine_pref_lookup 
ON user_cuisine_preferences(user_id, preference, cuisine_id);