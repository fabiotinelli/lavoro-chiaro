#!/usr/bin/env python3
"""Autore: Fabio Tinelli. Calcoli aritmetici locali, senza accessi esterni."""
import json
import re
import sys
from collections import Counter
from decimal import Decimal, InvalidOperation, localcontext, ROUND_HALF_UP

MAX_INPUT = 65536
MAX_VOCI = 600


def numero(x):
    """Accetta numeri decimali finiti, senza separatori ambigui."""
    if isinstance(x, bool) or not isinstance(x, (str, int, Decimal)):
        raise ValueError("Valore numerico mancante o non valido")
    s = str(x)
    if not re.fullmatch(r"[+-]?[0-9]{1,14}(?:\.[0-9]{1,8})?", s):
        raise ValueError("Usare numeri decimali con punto, senza simboli e separatori")
    n = Decimal(s)
    if not n.is_finite():
        raise ValueError("Valore non finito")
    return n


def testo(n):
    """Serializza il decimale senza conversione in virgola mobile."""
    return format(n, "f")


def mese_index(s):
    """Converte un mese nel suo indice cronologico."""
    if not isinstance(s, str) or not re.fullmatch(r"[0-9]{4}-(0[1-9]|1[0-2])", s):
        raise ValueError("Mese non valido, usare YYYY-MM")
    a, m = map(int, s.split("-"))
    if a < 1:
        raise ValueError("Anno non valido")
    return a * 12 + m - 1


def mese_testo(i):
    return f"{i // 12:04d}-{i % 12 + 1:02d}"


def calcola(d):
    """Verifica i campi richiesti ed esegue una sola operazione dichiarata."""
    if not isinstance(d, dict):
        raise ValueError("È richiesto un oggetto JSON")
    op = d.get("operazione")
    with localcontext() as ctx:
        ctx.prec = 40
        if op == "saldo":
            u = d["unita"]
            if u not in ("ore", "giorni"):
                raise ValueError("Unità ammessa: ore o giorni")
            i, m, g, r = (numero(d[k]) for k in ("iniziale", "maturato", "goduto", "rettifiche"))
            if m < 0 or g < 0:
                raise ValueError("Maturato e goduto devono essere non negativi; usare rettifiche per correzioni")
            return {"saldo": testo(i + m - g + r), "unita": u}
        if op == "confronto":
            p, c = numero(d["precedente"]), numero(d["corrente"])
            delta = c - p
            percentuale = testo((delta * 100 / p).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)) if p > 0 else None
            return {"differenza": testo(delta), "variazione_percentuale": percentuale}
        if op == "totali":
            v = d["voci"]
            if not isinstance(v, list) or not 1 <= len(v) <= MAX_VOCI:
                raise ValueError("Fornire da 1 a 600 voci omogenee")
            totale = sum((numero(x) for x in v), Decimal(0))
            return {"totale_calcolato": testo(totale), "scostamento_da_esposto": testo(totale - numero(d["esposto"]))}
        if op == "mesi_mancanti":
            i, f = mese_index(d["inizio"]), mese_index(d["fine"])
            presenti = d["presenti"]
            if f < i or f - i >= MAX_VOCI:
                raise ValueError("Intervallo invertito o oltre 600 mesi")
            if not isinstance(presenti, list) or len(presenti) > MAX_VOCI:
                raise ValueError("Elenco mesi non valido")
            conteggi = Counter(mese_index(x) for x in presenti)
            return {"mancanti": [mese_testo(x) for x in range(i, f + 1) if x not in conteggi],
                    "duplicati_da_verificare": [mese_testo(x) for x in sorted(conteggi) if conteggi[x] > 1],
                    "fuori_periodo": [mese_testo(x) for x in sorted(conteggi) if x < i or x > f]}
        raise ValueError("Operazione sconosciuta")


def main():
    """Legge solo stdin e restituisce JSON; non scrive file né effettua richieste."""
    try:
        raw = sys.stdin.read(MAX_INPUT + 1)
        if len(raw) > MAX_INPUT:
            raise ValueError("Input troppo grande")
        dati = json.loads(raw, parse_float=Decimal)
        risultato = calcola(dati)
        print(json.dumps({"ok": True, **risultato}, ensure_ascii=False))
        return 0
    except (ValueError, KeyError, TypeError, InvalidOperation) as e:
        msg = "Campo obbligatorio mancante" if isinstance(e, KeyError) else str(e)
        print(json.dumps({"ok": False, "errore": msg}, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    sys.exit(main())
