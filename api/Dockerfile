FROM python:3.13
RUN apt-get update && apt-get install -y --no-install-recommends curl
COPY . /app
WORKDIR /app
RUN pip install -r requirements.txt && useradd --system --uid 10001 patchwork
USER 10001
CMD python -m patchwork.app
