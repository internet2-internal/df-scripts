# GOBGP
FROM scratch AS gobgp
ARG GOBGP_TMPDIR
COPY $GOBGP_TMPDIR/ /
CMD ["/gobgpd"]

# Python script
FROM debian:buster AS rtbh-watch