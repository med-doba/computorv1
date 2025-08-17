
## Makefile (optional)
# ```make
.PHONY: run fmt lint

run:
	python3 -m src '5 * X^0 + 4 * X^1 - 9.3 * X^2 = 1 * X^0'

fmt:
	python3 -m pip install ruff
	ruff format src

lint:
	python3 -m pip install ruff
	ruff check src
