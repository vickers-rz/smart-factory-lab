.PHONY: test lint demo

test:
	pytest

lint:
	ruff check .

demo:
	python -m smart_factory_lab.simulator
