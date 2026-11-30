> Original detailed guide (Indonesian): installation, full DSL specification and examples. The English overview is in the [main README](../README.md).

# 🌍 DSL Perencanaan Perjalanan - ANTLR + Python

**Domain-Specific Language (DSL)** untuk perencanaan perjalanan yang dibangun menggunakan **ANTLR** dan **Python**.

Proyek ini merupakan implementasi lengkap DSL yang mencakup:
- ✅ Grammar ANTLR (.g4)
- ✅ Parser & Lexer (auto-generated)
- ✅ Python Model Classes
- ✅ Visitor Pattern untuk konversi Parse Tree
- ✅ Validator dengan Constraint Checking
- ✅ Text Generator (mirip MPS TextGen)
- ✅ JSON Generator
- ✅ Unit Tests (pytest)
- ✅ Contoh file DSL

---

## 📋 Daftar Isi

1. [Struktur Project](#struktur-project)
2. [Instalasi](#instalasi)
3. [Cara Menggunakan](#cara-menggunakan)
4. [Spesifikasi DSL](#spesifikasi-dsl)
5. [Constraint Rules](#constraint-rules)
6. [Testing](#testing)
7. [Arsitektur](#arsitektur)
8. [Diagram Alur](#diagram-alur)

---

## 📁 Struktur Project

```
TravelPlanDSL/
├── TravelPlan.g4              # Grammar ANTLR
├── generate_parser.ps1        # Script generate parser
├── main.py                    # Main script
├── requirements.txt           # Python dependencies
├── README.md                  # Dokumentasi
│
├── src/                       # Source code Python
│   ├── model.py              # Model classes (Perjalanan, Aktivitas, dll)
│   ├── visitor.py            # Visitor untuk konversi parse tree
│   ├── validator.py          # Validator dengan constraint checking
│   ├── generator_text.py     # Text generator (TextGen)
│   └── generator_json.py     # JSON generator
│
├── parser/                    # Generated parser (auto-generated oleh ANTLR)
│   ├── TravelPlanLexer.py
│   ├── TravelPlanParser.py
│   └── TravelPlanVisitor.py
│
├── examples/                  # Contoh file DSL
│   └── contoh.dsl
│
└── tests/                     # Unit tests
    ├── test_parser.py
    ├── test_validator.py
    └── test_generator.py
```

---

## 🚀 Instalasi

### 1. Install Java (untuk ANTLR)

ANTLR memerlukan Java Runtime. Download dan install dari:
- https://www.oracle.com/java/technologies/downloads/

Verifikasi instalasi:
```powershell
java -version
```

### 2. Install ANTLR

**Cara 1: Menggunakan pip (Recommended)**
```powershell
pip install antlr4-tools
```

**Cara 2: Manual Download**
1. Download ANTLR JAR dari https://www.antlr.org/download.html
2. Set CLASSPATH environment variable

### 3. Install Python Dependencies

```powershell
pip install -r requirements.txt
```

Dependencies yang diinstall:
- `antlr4-python3-runtime` - Runtime untuk parser ANTLR
- `pytest` - Framework untuk unit testing

### 4. Generate Parser dari Grammar

Jalankan script generate parser:

```powershell
.\generate_parser.ps1
```

Atau manual:
```powershell
antlr4 -Dlanguage=Python3 TravelPlan.g4 -o parser -visitor
```

---

## 💻 Cara Menggunakan

### 1. Jalankan Program dengan File DSL

```powershell
python main.py examples/contoh.dsl
```

Output:
- ✅ Parsing DSL
- ✅ Validasi constraints
- ✅ Generate laporan text
- ✅ Generate JSON output

### 2. Output Files

Setelah menjalankan program, akan dihasilkan:
- `examples/contoh_report.txt` - Laporan text
- `examples/contoh_output.json` - Output JSON

### 3. Contoh Output

**Text Report:**
```
============================================================
LAPORAN PERENCANAAN PERJALANAN
============================================================

📍 Tujuan: Bali
📅 Tanggal: 25 Desember 2025 — 30 Desember 2025

------------------------------------------------------------
🎯 AKTIVITAS
------------------------------------------------------------
1. Snorkeling
   ⏰ Waktu: 10:00
   ⏱️  Durasi: 120 menit
...
```

**JSON Output:**
```json
{
  "perjalanan": {
    "tujuan": "Bali",
    "tanggalMulai": "25 Desember 2025",
    "tanggalSelesai": "30 Desember 2025",
    "aktivitas": [...],
    "transportasi": [...],
    "akomodasi": [...]
  }
}
```

---

## 📝 Spesifikasi DSL

### Concepts

DSL ini memiliki 4 concepts utama:

#### 1. **Perjalanan** (Root Concept)
```
Perjalanan: <tujuan>
Mulai: <tanggal>
Selesai: <tanggal>
```

Properties:
- `tujuan` : string
- `tanggalMulai` : string
- `tanggalSelesai` : string

Children:
- `aktivitas[]` : Aktivitas
- `transportasi[]` : Transportasi
- `akomodasi[]` : Akomodasi

#### 2. **Aktivitas**
```
Aktivitas: <nama kegiatan>
WaktuMulai: <HH:MM>
Durasi: <menit>
```

Properties:
- `namaKegiatan` : string
- `waktuMulai` : string (format HH:MM)
- `durasi` : string (angka dalam menit)

#### 3. **Transportasi**
```
Transportasi: <jenis kendaraan>
Detail: <detail>
Berangkat: <HH:MM>
Tiba: <HH:MM>
```

Properties:
- `jenisKendaraan` : string
- `detail` : string
- `waktuBerangkat` : string (format HH:MM)
- `waktuTiba` : string (format HH:MM)

#### 4. **Akomodasi**
```
Akomodasi: <nama hotel>
Alamat: <alamat>
CheckIn: <HH:MM>
CheckOut: <HH:MM>
```

Properties:
- `namaHotel` : string
- `alamat` : string
- `checkIn` : string (format HH:MM)
- `checkOut` : string (format HH:MM)

### Contoh File DSL Lengkap

```dsl
Perjalanan: Bali
Mulai: 25 Desember 2025
Selesai: 30 Desember 2025

Aktivitas: Snorkeling
WaktuMulai: 10:00
Durasi: 120

Aktivitas: Surfing
WaktuMulai: 14:00
Durasi: 90

Transportasi: Pesawat
Detail: Garuda Indonesia GA-123
Berangkat: 08:00
Tiba: 10:00

Akomodasi: Hotel Nusantara
Alamat: Jalan Kuta Raya 123
CheckIn: 13:00
CheckOut: 12:00
```

---

## ✅ Constraint Rules

Validator akan memeriksa constraint berikut:

### 1. **Tujuan tidak boleh kosong**
```python
❌ Perjalanan:           # Error: tujuan kosong
✅ Perjalanan: Bali      # Valid
```

### 2. **tanggalMulai ≤ tanggalSelesai**
```python
❌ Mulai: 10 Januari 2025
   Selesai: 5 Januari 2025    # Error: tanggal mulai > selesai

✅ Mulai: 5 Januari 2025
   Selesai: 10 Januari 2025   # Valid
```

### 3. **waktuBerangkat < waktuTiba**
```python
❌ Berangkat: 15:00
   Tiba: 14:00                # Error: berangkat >= tiba

✅ Berangkat: 08:00
   Tiba: 10:00                # Valid
```

### 4. **Durasi harus angka positif**
```python
❌ Durasi: abc              # Error: bukan angka
❌ Durasi: -30              # Error: negatif
✅ Durasi: 120              # Valid
```

### 5. **checkIn ≤ checkOut**
```python
❌ CheckIn: 15:00
   CheckOut: 10:00          # Error: check-in > check-out

✅ CheckIn: 13:00
   CheckOut: 12:00          # Valid (hari berbeda)
```

---

## 🧪 Testing

### Jalankan Semua Tests

```powershell
pytest tests/ -v
```

### Jalankan Test Spesifik

```powershell
# Test parser saja
pytest tests/test_parser.py -v

# Test validator saja
pytest tests/test_validator.py -v

# Test generator saja
pytest tests/test_generator.py -v
```

### Test Coverage

```powershell
pytest tests/ --cov=src --cov-report=html
```

---

## 🏗️ Arsitektur

### 1. **Grammar Layer (ANTLR)**
- `TravelPlan.g4` - Definisi grammar DSL
- Lexer rules untuk tokenization
- Parser rules untuk struktur syntax

### 2. **Parser Layer (Auto-generated)**
- `TravelPlanLexer.py` - Tokenizer
- `TravelPlanParser.py` - Parser
- `TravelPlanVisitor.py` - Base visitor class

### 3. **Model Layer**
- `model.py` - Python dataclasses untuk representasi data
- Classes: `Perjalanan`, `Aktivitas`, `Transportasi`, `Akomodasi`

### 4. **Visitor Layer**
- `visitor.py` - Implementasi visitor pattern
- Konversi parse tree → Python objects

### 5. **Validation Layer**
- `validator.py` - Constraint checking
- Business rules validation

### 6. **Generation Layer**
- `generator_text.py` - Text report generator (TextGen)
- `generator_json.py` - JSON output generator

### 7. **Application Layer**
- `main.py` - Orchestration & CLI

---

## 📊 Diagram Alur

```
┌─────────────────┐
│   File DSL      │
│  (contoh.dsl)   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  ANTLR Lexer    │ ◄─── TravelPlan.g4
│  Tokenization   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  ANTLR Parser   │ ◄─── TravelPlan.g4
│  Parse Tree     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│    Visitor      │ ◄─── visitor.py
│ Parse Tree →    │
│ Python Objects  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Validator     │ ◄─── validator.py
│  Constraints    │
└────────┬────────┘
         │
         ├─────────────────┐
         │                 │
         ▼                 ▼
┌─────────────────┐ ┌─────────────────┐
│ Text Generator  │ │ JSON Generator  │
│   (TextGen)     │ │                 │
└────────┬────────┘ └────────┬────────┘
         │                   │
         ▼                   ▼
┌─────────────────┐ ┌─────────────────┐
│  report.txt     │ │  output.json    │
└─────────────────┘ └─────────────────┘
```

---

## 🎓 Konsep yang Diimplementasikan

### 1. **ANTLR Grammar**
- Lexer rules (keywords, tokens)
- Parser rules (struktur syntax)
- Context-free grammar

### 2. **Visitor Pattern**
- Traversal parse tree
- Konversi ke domain objects

### 3. **Constraint Validation**
- Business rules
- Data validation
- Error reporting

### 4. **Code Generation**
- TextGen (human-readable)
- JSON (machine-readable)

### 5. **Testing**
- Unit tests
- Integration tests
- Test-driven development

---

## 📚 Referensi

- **ANTLR Documentation**: https://www.antlr.org/
- **ANTLR Python Target**: https://github.com/antlr/antlr4/blob/master/doc/python-target.md
- **JetBrains MPS**: https://www.jetbrains.com/mps/

---

## 👨‍💻 Author

**Luthfi**  
Politeknik Negeri Bandung  
Mata Kuliah: Pemrograman Lanjut (PLP)  
Semester 3

---

## 📄 License

Educational Project - Politeknik Negeri Bandung

---

## 🙏 Acknowledgments

- ANTLR Team untuk framework parser yang powerful
- JetBrains untuk inspirasi MPS
- Dosen PLP untuk guidance

---

**Happy Coding! 🚀**
