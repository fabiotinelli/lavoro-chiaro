# Calcoli nel Gem

Autore: Fabio Tinelli

In questo Gem non c'è uno script locale: esegui i calcoli a mano, mostrando la formula, i dati e l'unità.

Formule:

- Saldo: iniziale + maturato - goduto + rettifiche. Maturato e goduto sono non negativi; le correzioni vanno nelle rettifiche, con il loro segno.
- Differenza e variazione percentuale: (corrente - precedente) e, in percentuale, la differenza diviso il precedente, solo se il precedente è positivo.
- Totale di voci: somma delle voci con il loro segno, da confrontare con il totale esposto nel documento.
- Mesi mancanti: confronta l'intervallo di mesi con l'elenco dei mesi presenti, segnalando anche i duplicati.

Regole:

- Leggi i numeri in formato italiano: `1.000,50` vale 1000,50 euro (il punto separa le migliaia, la virgola i decimali). Se il valore è ambiguo, chiedi conferma.
- Arrotonda gli importi in euro a due decimali solo alla fine.
- Non convertire ore in giorni senza un orario giornaliero documentato.
- Se manca un dato, non usare zero: scrivi che manca.
- Rileggi il risultato una seconda volta prima di presentarlo.
