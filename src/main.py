from menu import Menu

def main():
    menu = Menu()

    try:
        menu.menu_estoque()

    # Ctrl+C ou Ctrl+D encerram o programa sem mostrar erro na tela
    except (KeyboardInterrupt, EOFError):
        print(f'\nSaindo...')

if __name__ == "__main__":
    main()
