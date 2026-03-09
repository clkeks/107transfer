##
## EPITECH PROJECT, 2026
## G-MAT-200-MPL-2-1-107transfer-1
## File description:
## Makefile
##

NAME = 107transfer

SRC = main.py

TEST_DIR = tests

all:
	cp $(SRC) $(NAME)
	chmod +x $(NAME)
	@echo "$(NAME) is ready to run."

clean:
	@echo "Nothing to clean."

fclean: clean
	rm -f $(NAME)
	rm -f data
	rm -rf htmlcov
	rm -f .coverage
	rm -rf __pycache__
	rm -rf tests/__pycache__
	rm -rf .pytest_cache

re: fclean all

unit_tests:
	PYTHONPATH=. pytest $(TEST_DIR) -v

tests_run:
	PYTHONPATH=. pytest tests --cov=main --cov-report=term-missing