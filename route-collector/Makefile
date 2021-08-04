.DEFAULT=build

# Settings
GOBGP_PLATFORM=linux_amd64
GOBGP_VERSION=2.30.0
GOBGP_IMAGE=gobgp:latest

WATCH_IMAGE=rtbh-watch:latest

# Tools to download GoBGP
GOBGP_TMPDIR=gobgp-$(GOBGP_VERSION)
GOBGP_TARFILE=gobgp_$(GOBGP_VERSION)_$(GOBGP_PLATFORM).tar.gz

$(GOBGP_TMPDIR):
	mkdir $(GOBGP_TMPDIR) || true
	curl -L -s \
		--output $(GOBGP_TMPDIR)/$(GOBGP_TARFILE) \
		https://github.com/osrg/gobgp/releases/download/v$(GOBGP_VERSION)/$(GOBGP_TARFILE)
	cd $(GOBGP_TMPDIR); sha256sum -c ../gobgp.sum
	cd $(GOBGP_TMPDIR); tar xzf $(GOBGP_TARFILE)

pull:
	docker pull $(GOBGP_IMAGE)

build: $(GOBGP_TMPDIR)
	docker build -t $(GOBGP_IMAGE) --build-arg GOBGP_TMPDIR=$(GOBGP_TMPDIR) --target gobgp -f Dockerfile .
	docker build -t $(WATCH_IMAGE) --build-arg GOBGP_TMPDIR=$(GOBGP_TMPDIR) --target rtbh-watch -f Dockerfile .

push:
	docker push $(GOBGP_IMAGE)

clean:
	docker image rm $(GOBGP_IMAGE) || true
	rm -fr $(GOBGP_TMPDIR)

CT_GOBGP?=rtbh-gobgp

run: run-gobgpd run-rtbh-report

run-gobgpd:
	$(MAKE) stop
	docker run -itd \
		--name $(CT_GOBGP) \
		--net=host \
		$(GOBGP_IMAGE)

run-rtbh-report:
	docker run -it --rm \
		--net=host \
		$(WATCH_IMAGE) python /app/rtbh-watch.py --help

stop:
	docker stop $(CT_GOBGP) || true
	docker rm $(CT_GOBGP) || true

.PHONY: pull build push clean run run-gobgpd run-rtbh-watch stop