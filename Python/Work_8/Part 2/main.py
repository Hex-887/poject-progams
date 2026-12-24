"""Запуск калькулятора."""

from ui import run_once, show_menu

def main() -> None:
    show_menu()
    while run_once():
        pass

if __name__ == "__main__":
    main()
