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

Note: To stop the service later and remove their persisted container data (such as database contents), you may run:

```bash
docker compose down -v
```

#### 6. Set up the application
Set up the database and application by running the setup command:

```bash
python recipehelp.py setup
```

If you would like to add synthetic user data during setup, you may instead run:

```bash
python recipehelp.py setup --sample-users
```

If you would like to add synthetic user data AFTER setup, you may also run:

```bash
python recipehelp.py test users
```

After running these setup commands, you've completed setup, and can begin using the CLI!

