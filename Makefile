##
## EPITECH PROJECT, 2026
## G-MAT-200-MPL-2-1-107transfer-1
## File description:
## Makefile
##

NAME = 107transfer

all:
	cp main.py $(NAME)
	chmod +x $(NAME)
	@echo "$(NAME) is ready to run."

clean:
	@echo "Nothing to clean."

fclean: clean
	rm -f $(NAME)
	rm -f data

re: fclean all