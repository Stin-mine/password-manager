# 🔐 Password Manager

Gestore di password con interfaccia moderna scritto in **Python + CustomTkinter**.

## Funzionalità

- 🏠 **Dashboard** – totale credenziali, password deboli e forti
- 🔑 **Password salvate** – lista con ricerca (sito/email/username/telefono), card con occhio mostra/nascondi, copia, modifica ed elimina
- ➕ **Aggiungi / Modifica credenziale** – form con generatore password integrato (username ed email sono opzionali, ma ne serve almeno uno)
- 🎲 **Generatore password** – slider lunghezza (2–64), maiuscole/numeri/simboli, evita caratteri simili, barra di forza
- ⚙️ **Impostazioni** – master password, esporta/importa (.json o .txt), tema chiaro/scuro, toggle visibilità per ogni campo
- 🔐 **Master password legata alla cifratura** – opzionale; se attiva viene richiesta all'avvio. Si può attivare, modificare (password attuale / nuova / conferma) o disattivare dalle impostazioni
- 💬 **Pop-up personalizzati** – messaggi di conferma/errore in finestre coerenti col tema (niente dialoghi di sistema)
- 🔒 **Dati cifrati** – username, email, telefono e password sono cifrati su disco (Fernet se `cryptography` è installata, altrimenti fallback XOR). Con la master password attiva la chiave dei dati è derivata da essa: **senza master password i dati non sono decifrabili**

## Come funziona la cifratura

Si usa la **cifratura a busta** (envelope encryption):

1. Una chiave casuale (**DEK**) cifra i campi sensibili delle credenziali.
2. La DEK è a sua volta cifrata con una chiave (**KEK**) derivata dalla master
   password tramite PBKDF2-HMAC-SHA256 (200k iterazioni + salt) e salvata in
   `data/vault.json`.

Conseguenze:

- Senza la master password non si può ottenere la DEK → impossibile leggere i dati.
- Cambiare la master password ri-cifra **solo** la DEK (non tutte le credenziali).
- "Nessuna master password" = DEK cifrata con password vuota (modalità aperta,
  comoda ma non protetta). Attivando la master password i dati diventano protetti.

## Installazione

```bash
pip install -r requirements.txt
```

> `cryptography` è opzionale ma consigliata per una cifratura forte.

## Avvio

```bash
python main.py
```

## Struttura del progetto

```
password-manager/
├── main.py                 # avvio
├── requirements.txt
├── core/
│   ├── config.py           # percorsi, costanti, impostazioni di default
│   ├── vault.py            # cifratura a busta + master password (DEK/KEK)
│   ├── password_tools.py   # generazione e valutazione forza
│   └── storage.py          # lettura/scrittura JSON
├── ui/
│   ├── app.py              # finestra principale + sidebar
│   ├── login.py            # schermata master password all'avvio
│   ├── dialogs.py          # pop-up personalizzati (a tema)
│   ├── master_dialog.py    # modulo cambio master password
│   ├── dashboard.py
│   ├── passwords.py
│   ├── add_credential.py
│   ├── generator.py
│   └── settings.py
└── data/                   # creata al primo avvio
    ├── credentials.json    # credenziali (campi sensibili cifrati)
    ├── settings.json       # impostazioni
    └── vault.json          # salt + DEK cifrata — NON condividere
```

## Note di sicurezza

- Con la master password attiva, **se la dimentichi i dati NON sono recuperabili**:
  la chiave che li cifra dipende dalla master password. Annotala in un luogo sicuro.
- `data/vault.json` contiene il salt e la DEK cifrata: senza la master password non
  è utilizzabile. Tieni comunque al sicuro l'intera cartella `data/`.
- In modalità aperta (nessuna master password) i dati sono cifrati con una chiave
  derivata da password vuota: è una protezione debole (offuscamento), non sicura.
- L'**esportazione** produce un file in chiaro (per poterlo importare altrove):
  trattalo come dato sensibile.
- Questa app è pensata per uso personale/didattico. Per esigenze critiche usa un
  password manager con master password e audit di sicurezza.
