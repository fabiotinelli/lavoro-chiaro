# Lavoro Chiaro

Strumento informativo in italiano per capire buste paga, ferie, ROL, CCNL e diritti del lavoro dipendente in Italia. Versione 1.3.0.

Autore: Fabio Tinelli

## Per chi è

Per chi riceve una busta paga e non ha mai capito bene cosa c'è scritto, per chi ha dubbi su ferie, permessi o contratto, e per chi ha un problema con l'azienda e non sa da dove cominciare. Non serve saperne niente: Lavoro Chiaro spiega ogni termine in parole semplici, dice cosa è normale e cosa conviene verificare, e indica a chi rivolgersi (ufficio paghe, sindacato, patronato).

Esempi di domande: "Non capisco la mia busta paga, me la spieghi voce per voce?", "Quante ferie e ROL mi restano?", "Questo mese il netto è più basso, perché?", "Mi hanno mandato una contestazione, cosa faccio?"

## Contenuto

- `chatgpt/`: plugin per ChatGPT (manifest con blocco `com.openai`, skill, riferimenti, script di calcolo facoltativo).
- `claude/`: plugin per Claude Code (manifest in `.claude-plugin/plugin.json`, skill e riferimenti; senza script, per i requisiti della directory).
- `gemini/`: Gem per Gemini. Il testo da incollare nelle istruzioni è in `istruzioni-gem.md`; i file da caricare nella sezione Knowledge sono in `knowledge/`.

## Cosa fa

- Spiega le voci della busta paga in parole semplici e confronta due cedolini.
- Include un glossario e una mappa per leggere il cedolino, per chi parte da zero.
- Verifica saldi di ferie, ROL e permessi, e calcola differenze.
- Segnala i dati mancanti e prepara domande per l'ufficio paghe, il sindacato o il patronato.
- Propone un registro storico mensile anonimizzato, che l'utente salva nella propria cartella.

## Limiti

Le risposte sono informative e possono contenere errori. Non sostituiscono un professionista abilitato: per controversie, scadenze o decisioni importanti, rivolgiti a un consulente del lavoro, un avvocato o il patronato.

Il plugin non conserva documenti e non crea cartelle. Oscura i dati personali prima di condividere una busta paga: codice fiscale, IBAN, indirizzo e matricola.

## Installazione

**Claude Code**

```
/plugin install lavoro-chiaro --marketplace fabiotinelli/lavoro-chiaro
```

**ChatGPT**

Scarica `releases/Lavoro-Chiaro-1.3.0.zip` (contiene il contenuto della cartella `chatgpt/`) e caricalo dalla sezione plugin, se l'opzione è disponibile per il tuo account.

Nota per chi modifica il progetto: in `chatgpt/` ci sono due manifest con lo stesso testo (`plugin.json` e `.codex-plugin/plugin.json`). Aggiornali insieme e rigenera lo ZIP.

**Gemini**

Crea un Gem su gemini.google.com: incolla il testo di `gemini/istruzioni-gem.md` nelle istruzioni e carica i file della cartella `gemini/knowledge/` nella sezione Knowledge.

## Autore

Fabio Tinelli, sito web: [fabiotinelli.it](https://fabiotinelli.it). Per segnalazioni, dubbi o suggerimenti scrivi dal sito o apri una segnalazione su GitHub.

## Licenza

MIT. Puoi usare, modificare e ridistribuire il progetto, anche per fini commerciali, purché mantieni la nota di copyright e citi l'autore, Fabio Tinelli. Vedi il file LICENSE.
