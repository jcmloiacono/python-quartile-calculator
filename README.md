# Python Quartile Calculator

[English](#english) | [Italiano](#italiano)

## English

A small Python exercise for calculating the first, second and third quartiles of a numerical data set. This version updates an earlier exercise from [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal/tree/master/Practicas).

It uses the **median-of-halves** convention: sort the values, find the overall median, then find the medians of the lower and upper halves. For an odd number of observations, the middle value is excluded from both halves. Other quartile conventions can yield different results.

### Usage

Python 3 is required; no third-party packages are needed. Provide at least two finite numbers:

```bash
python3 quartiles.py 1 2 3 4 5
# Q1: 1.5
# Q2: 3.0
# Q3: 4.5
```

The command accepts integers and decimal values, using Python floating-point numbers. It rejects missing, non-numeric or non-finite inputs.

## Italiano

Un piccolo esercizio Python per calcolare il primo, il secondo e il terzo quartile di un insieme di valori numerici. Questa versione aggiorna un precedente esercizio di [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal/tree/master/Practicas).

Utilizza il metodo della **mediana delle metà**: ordina i valori, trova la mediana complessiva e poi le mediane delle due metà. Se il numero di osservazioni è dispari, il valore centrale viene escluso da entrambe le metà. Altri metodi possono produrre risultati diversi.

### Utilizzo

È necessario Python 3; non servono pacchetti di terze parti. Inserire almeno due numeri finiti:

```bash
python3 quartiles.py 1 2 3 4 5
# Q1: 1.5
# Q2: 3.0
# Q3: 4.5
```

Il comando accetta interi e valori decimali usando i numeri a virgola mobile di Python. Rifiuta input mancanti, non numerici o non finiti.
