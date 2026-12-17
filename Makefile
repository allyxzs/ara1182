.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1182 demo
grafico:
	./bin/ara1182 grafico assets/grafico.svg
serve:
	./bin/ara1182 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1182 grafico /tmp/ara1182-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1182-grafico-check.svg
	./bin/ara1182 demo > /dev/null
	./bin/ara1182 journal exemplo/diario.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
