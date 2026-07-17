"""Punto di avvio dell'applicazione Password Manager.

Esegui con:  python main.py
"""
import sys


def main():
    try:
        import customtkinter  # noqa: F401
    except ImportError:
        print(
            "CustomTkinter non è installato.\n\n"
            "Installa le dipendenze con:\n"
            "    pip install -r requirements.txt\n"
            "oppure:\n"
            "    pip install customtkinter cryptography\n"
        )
        sys.exit(1)

    from core import vault
    if not vault.vault_exists():
        vault.create("")            # primo avvio: cassaforte non protetta (sbloccata)
    elif vault.is_protected():
        from ui.login import LoginWindow
        login = LoginWindow()
        login.mainloop()
        if not login.authenticated:
            return                  # accesso non effettuato: l'app non parte
    else:
        vault.unlock("")            # cassaforte aperta: sblocca con password vuota

    from ui.app import App
    App().mainloop()


if __name__ == "__main__":
    main()
