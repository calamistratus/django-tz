FROM python:3.13-slim
LABEL authors='calamistratus'

WORKDIR /app/

RUN apt-get update
RUN apt-get install -y gcc

RUN pip install --upgrade pip
RUN pip install poetry

COPY pyproject.toml poetry.lock ./

RUN poetry config virtualenvs.create false
RUN poetry install --no-root

COPY /app/  .
ENV PYTHONPATH=./

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]