-- Contains synthetic user data.
-- Use for testing purposes.

INSERT INTO users (email, display_name) VALUES
('alice@example.com', 'Alice'),
('bob@example.com', 'Bob'),
('dave@example.com', 'Dave'),
('carol@example.com', 'Carol'),
('eve@example.com', 'Eve'),
('frank@example.com', 'Frank'),
('grace@example.com', 'Grace'),
('hank@example.com', 'Hank'),
('mark@example.com', 'Mark'),
('jack@example.com', 'Jack');

INSERT INTO user_diets (user_id, diet_id) VALUES
(1,4), (2,1), (2,3), (3,2), (3,4), (4,1), (5,3),
(6,2), (7,4), (8,1), (9,2), (9,3), (10,4);

INSERT INTO user_health_labels (user_id, health_label_id) VALUES
(1,4), (2,1), (2,3), (3,2), (3,4), (4,1), (5,3),
(6,2), (7,4), (8,1), (9,2), (9,3), (10,4);

INSERT INTO user_cuisine_preferences (user_id, cuisine_id, preference) VALUES
(1,1,'LIKE'), (1,5,'EXCLUDE'), (2,2,'LIKE'), (2,3,'EXCLUDE'),
(3,4,'LIKE'), (3,1,'EXCLUDE'), (4,3,'LIKE'), (4,2,'EXCLUDE'),
(5,5,'LIKE'), (5,4,'EXCLUDE'), (6,1,'LIKE'), (6,3,'EXCLUDE'),
(7,2,'LIKE'), (7,5,'EXCLUDE'), (8,4,'LIKE'), (8,1,'EXCLUDE'),
(9,3,'LIKE'), (9,2,'EXCLUDE'), (10,5,'LIKE'), (10,4,'EXCLUDE');

INSERT INTO user_ingredient_preferences (user_id, ingredient_id, preference) VALUES
(1,5,'LIKE'), (1,2,'EXCLUDE'), (2,6,'LIKE'), (2,3,'EXCLUDE'),
(3,7,'LIKE'), (3,4,'EXCLUDE'), (4,5,'LIKE'), (4,1,'EXCLUDE'),
(5,6,'LIKE'), (5,2,'EXCLUDE'), (6,7,'LIKE'), (6,3,'EXCLUDE'),
(7,5,'LIKE'), (7,4,'EXCLUDE'), (8,6,'LIKE'), (8,1,'EXCLUDE'),
(9,7,'LIKE'), (9,2,'EXCLUDE'), (10,5,'LIKE'), (10,3,'EXCLUDE');

INSERT INTO user_nutrition_goals (user_id, nutrient_id, min_quantity, max_quantity) VALUES
(1,1,1800.0,2200.0), (1,2,60.0,NULL),
(2,3,NULL,250.0), (2,4,40.0,70.0),
(3,1,1500.0,1900.0), (3,5,NULL,1800.0),
(4,2,80.0,120.0), (4,4,NULL,60.0),
(5,1,2000.0,2400.0), (5,3,200.0,300.0),
(6,4,30.0,50.0), (6,5,1000.0,NULL),
(7,1,1600.0,2000.0), (7,2,50.0,90.0),
(8,3,NULL,350.0), (8,4,25.0,NULL),
(9,1,1700.0,2100.0), (9,5,NULL,2000.0),
(10,2,70.0,110.0), (10,3,180.0,280.0);