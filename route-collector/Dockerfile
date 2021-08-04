# GOBGP
FROM scratch AS gobgp
ARG GOBGP_TMPDIR
COPY $GOBGP_TMPDIR/ /
CMD ["/gobgpd"]

# Python script
FROM python:3-alpine AS rtbh-watch
RUN mkdir /app
ARG GOBGP_TMPDIR
COPY $GOBGP_TMPDIR/gobgp /usr/bin/
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r /app/requirements.txt
COPY rtbh-watch.py /app/
CMD [ "python", "/app/rtbh-watch.py" ]