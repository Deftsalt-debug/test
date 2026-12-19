.PHONY: verify lint typecheck test build
verify: lint typecheck test build
lint:
	python -m ruff check .
	python -m ruff format --check .
typecheck:
	python -m mypy --strict .
test:
	python -m unittest -v
build:
	mkdir -p build
	git archive --format=zip --prefix=test/ --output=build/test.zip HEAD
	python -m zipfile -t build/test.zip
