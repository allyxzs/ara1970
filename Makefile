.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1970 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1970 demo
grafico:
	./bin/ara1970 grafico assets/grafico.svg
serve:
	./bin/ara1970 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1970 grafico /tmp/ara1970-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1970-grafico-check.svg
	./bin/ara1970 demo > /dev/null
	./bin/ara1970 andean exemplo/andean.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
