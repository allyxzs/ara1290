.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1290 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1290 demo
grafico:
	./bin/ara1290 grafico assets/grafico.svg
serve:
	./bin/ara1290 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1290 grafico "$${TMPDIR:-/tmp}/ara1290-grafico-check.svg"
	diff assets/grafico.svg "$${TMPDIR:-/tmp}/ara1290-grafico-check.svg"
	./bin/ara1290 demo > /dev/null
	./bin/ara1290 campaigns exemplo/campanhas.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
