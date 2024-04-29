FROM python:3.11

WORKDIR /remover/

COPY pyproject.toml /remover/

RUN apt-get update
RUN apt-get install -y libgl1-mesa-glx
RUN pip install poetry
RUN poetry config virtualenvs.create false
RUN poetry lock
RUN poetry install --no-root

ENV APP_MODULE=main:app

COPY . /remover/.

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8002"]
