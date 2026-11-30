# 🌍 Travel Plan DSL

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![ANTLR](https://img.shields.io/badge/ANTLR-4.13-E34F26)](https://www.antlr.org/)
[![Tests](https://img.shields.io/badge/tests-21%20passing-2ea44f?logo=pytest&logoColor=white)](tests/)

A small domain-specific language for writing travel itineraries in plain text. A compiler checks the
plan against business rules, then generates a text report and JSON.

> **Team project (Tugas Besar):** Advanced Programming course (*Pemrograman Lanjut*), Informatics Engineering, Politeknik Negeri Bandung, semester 3.
<!-- TODO(Luthfi): add your specific contribution and the team members' names here. -->

## The problem

Itineraries usually live in free-form documents, so mistakes such as an end date before the start date,
arriving before departing, or checking out before checking in only show up when the trip is already
under way. Writing the plan in a DSL makes those rules **machine-checkable at the moment the plan is written**.
It is the same idea as validating a business form before it is saved.

## Example

```text
Perjalanan: Yogyakarta
Mulai: 5 Maret 2026
Selesai: 6 Maret 2026

Aktivitas: Mengunjungi Candi Borobudur
WaktuMulai: 08:00
Durasi: 240

Transportasi: Kereta Api
Detail: Argo Lawu Eksekutif
Berangkat: 06:00
Tiba: 07:00

Akomodasi: Hotel Tentrem
Alamat: Jalan Malioboro 10
CheckIn: 11:00
CheckOut: 12:00
```

A valid plan compiles to a text report and [JSON](output/yogyakarta_output.json):

```text
$ python main.py examples/yogyakarta.dsl
[1] Melakukan Parsing & Syntax Check...   [OK] Sintaks Valid.
[2] Melakukan Validasi Logika Bisnis...   [OK] Logika Valid.
[3] Generating Output...
[OK] Laporan text berhasil disimpan ke: output/yogyakarta_report.txt
[OK] JSON berhasil disimpan ke: output/yogyakarta_output.json
```

An invalid plan is rejected with a precise message (fail-fast):

```text
$ python main.py examples/test_error_tanggal.dil
[OK] Sintaks Valid.
[X] VALIDASI GAGAL: Ditemukan 1 masalah logika.
   Ref: [X] [RENTANG TANGGAL] Tanggal selesai '5 Desember 2025' TIDAK BOLEH lebih awal
        dari tanggal mulai '10 Desember 2025'. Rentang tanggal tidak valid!
[!] PROSES DIHENTIKAN. Silakan perbaiki logika data Anda.
```

## Features

- **Grammar** ([`TravelPlan.g4`](TravelPlan.g4)) with four concepts: trip, activity, transport, accommodation
- **Visitor** that turns the parse tree into typed Python model classes
- **Validator** with business rules:
  - the trip destination is required, and the date range must be valid
  - an activity's duration is a positive whole number and its time is `HH:MM`
  - for transport, arrival comes after departure
  - for accommodation, check-out comes after check-in
  - names may not contain suspicious characters
- **Syntax errors** reported by a custom ANTLR error listener
- **Generators** for a text report and JSON
- **21 unit tests** (parser, validator, generators) with pytest, plus example files for each error type in [`examples/`](examples)

## Tech stack

Python · ANTLR 4 · pytest

## Getting started

```bash
pip install -r requirements.txt
python main.py examples/yogyakarta.dsl     # valid plan → output/
python main.py examples/test_error_durasi.dil   # see a validation error
python -m pytest -q                         # 21 passed
```

The generated parser is committed in `parser/`. To regenerate it after changing the grammar, you need
Java and ANTLR 4.13: run `./generate_parser.ps1`.

## Project structure

```
TravelPlan.g4        grammar
parser/              ANTLR-generated lexer/parser/visitor
src/visitor.py       parse tree → model
src/model.py         Perjalanan, Aktivitas, Transportasi, Akomodasi
src/validator.py     business rules
src/generator_*.py   text and JSON output
src/error_listener.py  readable syntax errors
tests/               pytest suites
examples/            valid plans and one file per error type
```

## What I learned / key decisions

- **Separate syntax from business rules.** The grammar only decides *shape*; `validator.py` decides *meaning*. New rules don't touch the parser. This is the same split as form schema vs. business validation in an ERP.
- **Visitor pattern for outputs.** Converting the parse tree into plain model objects once means every generator (text, JSON, …) works on the same clean model.
- **Fail fast, explain clearly.** Errors name the field and the rule that was broken, because the user is a planner, not a programmer.
- **One example per failure mode.** Keeping an example file for every error type makes behaviour easy to demonstrate and to regression-test.

<sub>The full Indonesian guide with the complete DSL specification is in [`docs/GUIDE_ID.md`](docs/GUIDE_ID.md).</sub>
