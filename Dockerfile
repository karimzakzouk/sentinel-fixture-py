FROM python:3.12-alpine
WORKDIR /app
ARG GIT_REV=unknown
LABEL org.opencontainers.image.source="https://github.com/karimzakzouk/sentinel-fixture-py"
LABEL org.opencontainers.image.revision="$GIT_REV"
COPY . .
EXPOSE 8082
ENTRYPOINT ["python3", "server.py"]
