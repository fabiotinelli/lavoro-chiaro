# Registro storico del lavoratore

Autore: Fabio Tinelli

Il registro è una tabella che l'utente salva nella propria cartella e aggiorna a ogni nuova busta paga o saldo. Serve a non perdere il filo: ferie, ROL, permessi e retribuzione nel tempo. Lo genera la skill nella conversazione; la skill non conserva nulla tra una conversazione e l'altra e non crea cartelle.

## Quando proporlo

Proponilo una sola volta per conversazione, e solo se:

- l'utente ha condiviso almeno un documento, oppure
- chiede di tenere traccia nel tempo o di confrontare più mesi.

Formula la proposta in una frase, per esempio: "Vuoi che prepari un registro con una riga per ogni mese, da salvare tra i tuoi file?". Se l'utente dice di no, non riproporlo nella stessa conversazione.

## Colonne

Usa queste colonne, in quest'ordine. Lascia vuota la cella se il dato non è nel documento; non usare zero come sostituto.

| Colonna | Contenuto |
|---|---|
| mese_competenza | YYYY-MM |
| tipo | ordinaria, mensilità aggiuntiva, conguaglio o rettifica |
| livello | livello contrattuale, se documentato |
| ore_ordinarie | ore retribuite nel mese, se documentate |
| lordo | retribuzione lorda, in euro |
| netto | netto in busta, in euro |
| ferie_saldo | saldo ferie a fine mese, con unità (ore o giorni) |
| rol_saldo | saldo ROL a fine mese, con unità |
| permessi_saldo | saldo permessi a fine mese, con unità |
| note | scostamenti, mesi mancanti, dubbi da verificare |

## Cosa non inserire mai

- Nome, codice fiscale, matricola, IBAN, indirizzo, codice cliente o qualsiasi dato identificativo.
- Le voci particolari: trattenute sindacali, malattia, infortunio, invalidità, pignoramenti, cessione del quinto.
- Estratti di documenti o copie di testo: solo importi e saldi, già anonimizzati.

## Regole di compilazione

- Un mese per riga, in ordine cronologico. Se un mese manca, lascia la riga con "mancante" nelle note.
- Importi in euro con due decimali, con il punto come separatore.
- Saldi con l'unità esplicita. Non convertire ore in giorni senza orario giornaliero documentato.
- Alla fine, segnala le righe da verificare e i mesi mancanti.

## Cosa dire all'utente

- Il file lo salva lui, nella sua cartella. La skill non lo conserva e non lo ritrova in una conversazione successiva: alla prossima sessione deve ricaricare il registro, incollandolo o allegandolo.
- Il registro contiene dati personali anche se anonimizzato: conservalo come un documento di lavoro.
- Se la piattaforma non offre un archivio, non dichiarare che i dati sono salvati.
