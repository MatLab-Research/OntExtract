# Installation

OntExtract can be used in three ways.

| Method | Use |
|--------|-----|
| **Live demo** | Try the application without an installation |
| **Docker** | Run the application locally (recommended) |
| **Manual installation** | Change the code or use a custom deployment |

## Live Demo

The demo is at [ontextract.ontorealm.net](https://ontextract.ontorealm.net). Log in as `demo` with the password `demo123`. The account has access to a sample experiment.

## Docker

### Prerequisites

- Docker Engine 20.10+
- Docker Compose 2.0+
- 4 GB of RAM
- 10 GB of free disk space

| System | Software |
|--------|----------|
| **Windows** | Docker Desktop with WSL2 integration |
| **macOS** | Docker Desktop |
| **Linux** | Docker Engine with the Docker Compose plugin |

### Start the Services

```bash
git clone https://github.com/MatLab-Research/OntExtract.git
cd OntExtract
docker-compose up -d
```

The command starts the web application on http://localhost:8765, a PostgreSQL database, Redis, and a Celery worker.

### Default Login

- **Username**: `admin`
- **Password**: `admin123`

Change this password if other people can reach the installation.

### Enable LLM Features

LLM orchestration and text cleanup require an Anthropic API key. Create the file `.env`:

```bash
cp .env.docker .env
```

Add the key to the file:

```bash
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

Restart the services:

```bash
docker-compose up -d
```

### Common Commands

```bash
# View logs
docker-compose logs -f

# Stop the services and keep the data
docker-compose stop

# Remove the containers and keep the data volumes
docker-compose down

# Remove the containers and delete the data
docker-compose down -v

# Rebuild after code changes
docker-compose up -d --build
```

### Troubleshooting

**A port is already in use.** The services use the ports 8765, 5433, and 6380 of the host. Stop the program that uses the port, or change the port in `docker-compose.yml`.

**The web container does not start.** Inspect its log and restart it:

```bash
docker-compose logs web
docker-compose restart web
```

**The database cannot be reached.** Check the database, then restart the web service. The web service creates the schema on a new database and runs the migrations on an existing one:

```bash
docker-compose exec postgres pg_isready -U postgres
docker-compose restart web
```

## Manual Installation

### Requirements

- Python 3.12+
- PostgreSQL 14+ with the pgvector extension
- Redis 6+

### System Packages

These commands are for Ubuntu and Debian:

```bash
# Install system dependencies
sudo apt-get update
sudo apt-get install -y postgresql-14 postgresql-14-pgvector redis-server python3.12 python3.12-venv

# Create the database
sudo -u postgres psql -c "CREATE DATABASE ontextract_db;"
sudo -u postgres psql -d ontextract_db -c "CREATE EXTENSION vector;"
```

### Python Environment

```bash
# Create a virtual environment
python3.12 -m venv venv
source venv/bin/activate

# Install the dependencies
pip install -r requirements.txt
python -m spacy download en_core_web_sm

# Download the embedding models (about 500 MB)
python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('all-MiniLM-L6-v2'); SentenceTransformer('all-mpnet-base-v2')"
```

### Configuration

Copy the environment template:

```bash
cp .env.example .env
```

Set these values in `.env`:

```bash
DATABASE_URL=postgresql://postgres:password@localhost:5432/ontextract_db
REDIS_URL=redis://localhost:6379/0
SECRET_KEY=your-secret-key-here
ANTHROPIC_API_KEY=sk-ant-your-key-here  # optional
```

### Initialize the Database

```bash
# Create the schema on a new database
python -c "from app import create_app, db; app = create_app(); app.app_context().push(); db.create_all()"
flask db stamp head

# Add the default prompt templates and settings
flask seed-defaults

# Create the administrator account
python init_admin.py
```

The migrations update an existing database and cannot create the first schema. Use `flask db upgrade` for later updates.

### Start the Services

Run each command in its own terminal. Redis needs no terminal if it runs as a system service.

```bash
redis-server
```

```bash
celery -A celery_config.celery worker --loglevel=info
```

```bash
python run.py
```

The application is available at http://localhost:8765.

## Hardware

| Resource | Minimum | Recommended |
|----------|---------|-------------|
| **CPU** | 2 cores | 4 cores |
| **RAM** | 4 GB | 8 GB |
| **Disk** | 10 GB | 20 GB |

## Next Step

[First Login](first-login.md) describes the default account and the navigation.
