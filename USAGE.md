# Setup & Usage

## Setup

### Prerequisites

Make sure you have installed:

- Docker
- Docker Compose
- Python 3.11 (if running locally)
- Redis (if not using Docker)
- PostgreSQL (if not using Docker)

### Enviornment Variables

```sh
GROQ_API_KEY=
SERPER_API_KEY=
```

### Docker

```sh
docker-compose up
```

### Dependencies

```sh
# you may use venv

pip install -m requirements.txt
```

### Running

- Run celery using

```sh
celery -A celery_app.celery_app worker --pool=solo --loglevel=info
```

- Run application using

```sh
python3 main.py
```

## Usage

Find the OpenAPI docs at:

```sh
http://0.0.0.0:8000/docs # swagger
http://0.0.0.0:8000/redoc # redoc
```
