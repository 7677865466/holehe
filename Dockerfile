FROM python:3.13.9-slim-trixie
COPY . /opt/holehe
WORKDIR /opt/holehe
RUN pip install --no-cache-dir .
ENTRYPOINT ["holehe"]
