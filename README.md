# Python learning

My Python exercises. I started in December 2026 and add new ones as I go.

**How I work:** I follow a beginner course and practice every topic here on a different example. An AI assistant (Claude Code) writes the exercise texts and asks me questions when I get stuck. I write the solutions. The exercise texts are in Serbian.

## Exercises

| File | Topic | Finished |
|---|---|---|
| `dostava.py` | input, numbers, a delivery price with tax | 2026-12-20 |
| `liste.py` | lists: reading, adding, removing, sorting | 2026-12-23 |
| `prosek.py` | a function that returns the average of a list | 2026-12-25 |
| `while_gorivo.py` | `while` loop: how many days the fuel lasts | 2026-12-26 |
| `mala_kasa_2.py` | a small cash register: dictionary, `while` and input together | 2026-12-27 |
| `recnik_citanje.py` | reading from a dictionary | 2026-12-27 |
| `recnik_get.py` | `.get` and `None`: what to do when something is missing | 2026-12-28 |
| `funkcija_if.py` | `if` and `else` inside a function | 2026-12-28 |
| `recnici_ponavljanje.py` | a list of dictionaries again: a filter, and a sum inside a function | 2026-12-30 |
| `lista_u_listi.py` | a list inside a list, and a loop inside a loop | 2026-12-30 |
| `zbir_po_redu.py` | a loop inside a loop: a separate total for each row | 2026-12-30 |
| `recnik_u_recniku.py` | a dictionary inside a dictionary, and a `for` loop through it | 2026-12-30 |
| `try_except.py` | `try` and `except`: text that is not a number | 2026-12-30 |
| `try_recnik.py` | a list, a dictionary and `try` together: prices written as text | 2026-12-30 |
| `ponuda.py` | a price quote for a customer: list, dictionary, function and `try` | 2026-12-31 |
| `delovi.py` | spare parts: a price from a dictionary, and counting the ones that have a price | 2026-12-31 |
| `fajlovi.py` | reading numbers from a text file, adding them up, and writing the total to a new file | 2027-01-01 |
| `fajlovi_2.py` | files again: hours from a file, the pay in a new file, and adding text to its end | 2027-01-01 |
| `json_cene.py` | JSON: load prices from a file, add a new one, and save them | 2027-01-01 |
| `klase.py` | classes: customers and their debts, objects in a list, and a function inside a class | 2027-01-02 |
| `klase_2.py` | classes again, from scratch: workers, their pay, and who works full time | 2027-01-02 |

## Code reviews

I also learn by reading code. Each file in `reviews` uses shortened code from a small app written with AI. I predict what it prints, find a bug that was put there on purpose, and make a small change.

| File | App the code comes from | Finished |
|---|---|---|
| `pregled_1.py` | inbox triage: how urgent an email is | 2026-12-26 |
| `pregled_2.py` | sky clock: weather advice | 2026-12-26 |
| `pregled_4.py` | inbox triage: checking the answer an AI gives | 2026-12-30 |
| `pregled_4b.py` | inbox triage: finding a name or phone number the AI made up | 2026-12-31 |
| `pregled_5.py` | invoice reminders: one letter for each customer | 2027-01-02 |

## Run

You need Python 3.12 or newer and nothing else.

```
python exercises/liste.py
```

`fajlovi.py`, `fajlovi_2.py` and `json_cene.py` look for their data files in the current folder, so run them from `exercises`:

```
cd exercises
python fajlovi.py
```
