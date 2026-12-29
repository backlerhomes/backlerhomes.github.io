HUGO = docker compose run --rm --user "$(shell id -u):$(shell id -g)" hugo

.PHONY: render serve preview check toolchain-status
render:
	$(HUGO) --gc --minify --cleanDestinationDir --panicOnWarning

preview: serve

serve:
	docker compose run --rm --service-ports --user "$(shell id -u):$(shell id -g)" hugo server --baseURL http://localhost:1316/ --appendPort=false --liveReloadPort 1316 --renderToMemory --bind 0.0.0.0

toolchain-status:
	$(HUGO) version

check: render
	python3 scripts/check_site.py
