# Recipe Help: 

**Recipe Help** is a recipe recommendation system that enables users to explore recipes that fit their needs. It is accessible via a CLI application.

### Dataset Attribution
This project uses the [recipes-with-nutrition](https://huggingface.co/datasets/datahiveai/recipes-with-nutrition) dataset provided by [DataHive AI](https://huggingface.co/datahiveai) under the terms of the [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en) license.

* **Modifications:** Data is ingested into a database environment. During this process, some values may be normalized or excluded where appropriate.

### Setup
If you would like to set up **RecipeHelp** on your machine, you will need the software below:

| Software | Version |
|---|---|
| Python | 3.14.x |
| pip | Latest |
| Docker / Docker Compose | Latest |

To configure and run the application locally, follow these steps:

#### 1. Clone this Repository
```bash
git clone https://github.com/DerriDamja/RecipeHelp
cd RecipeHelp
```

#### 2. Configure your .env
```bash
cp .env.example .env
```

Edit the values in your .env to your needs.
You may have to populate variables such as:
- POSTGRES_USER
- POSTGRES_PASSWORD

#### 3. Set up a Python virtual environment
This project recommends Python 3.14.x.

```bash
python3.14 -m venv .venv
```

Activate the venv:

**Linux / macOS:**
```bash
source .venv/bin/activate
```

**Windows (PowerShell):**
```bash
.venv\Scripts\Activate.ps1
```

#### 4. Install dependencies
You may install necessary dependencies using pip:
```bash
pip install -r requirements.txt
```

#### 5. Start Docker Services
Start configured services:

```bash
docker compose up -d
```

You may verify the running containers using:

```bash
docker compose ps
```

Note: To stop the service later, you may run:

```bash
docker compose down
```

Note: To stop the service later and remove persisted container data, such as database content, you may run:

```bash
docker compose down -v
```

#### 6. Set up the application
Set up the database and application by running the setup command. Note that this may take a few minutes:

```bash
python recipehelp.py setup
```

If you do not want indexes to be automatically added, you may instead run:

```bash
python recipehelp.py setup --no-add-indexes
```

If you would like to add synthetic user data after setup, you may also run:

```bash
python recipehelp.py test users
```

This will add example users such as: "alice@example.com", "mark@example.com", and more. You may find all example users and their information in `RecipeHelp/sql/sample_users.sql`

After running these setup commands, you've completed setup, and can begin using the CLI!

### CLI Usage Guide

RecipeHelp offers various commands to interact with the system and find recipes.

Create a new user account (interactive):
```bash
python recipehelp.py user create
```

Add a new user diet (interactive):
```bash
python recipehelp.py user diet {email}
```

Add a new user health label (interactive):
```bash
python recipehelp.py user health {email}
```

Add a new user cuisine preference (interactive):
```bash
python recipehelp.py user cuisine {email}
```

Add a new user ingredient preference (interactive):
```bash
python recipehelp.py user ingredient {email}
```

Add a new user nutrition goal (interactive):
```bash
python recipehelp.py user nutrition {email}
```

View user information:
```bash
python recipehelp.py user rundown {email}
```

Recommend Recipes:
```bash
python recipehelp.py recommend {email}
```

Search highest protein recipes:
```bash
python recipehelp.py protein
```

Search highest protein vegan recipes:
```bash
python recipehelp.py "vegan protein"
```

Search entrees using a specific ingredient:
```bash
python recipehelp.py entree {ingredient name, ex: zucchini}
```

Search low-sugar desserts:
```bash
python recipehelp.py desserts
```

Search beverages:
```bash
python recipehelp.py beverages
```

Setup:
```bash
python recipehelp.py setup
```

Adding synthetic user data:
```bash
python recipehelp.py test users
```

### Evaluation

If you would like to evaluate any SQL queries yourself, you may use the provided evaluation scripts located under `sql/evaluate/`. These may be executed in the PostgreSQL database, provided that the database has been set up and populated.

For reproducible evaluation of the recommendation query, I recommend adding sample users to ensure that the recommendation runs for the same example user. You may do this using the "test users" command outlined in the [CLI Usage Guide](#cli-usage-guide)

To enter the database and execute SQL queries manually, you may enter the container via:
```bash
docker exec -it recipe-postgres psql -U {YOUR USER FROM .env} -d recipehelp
```