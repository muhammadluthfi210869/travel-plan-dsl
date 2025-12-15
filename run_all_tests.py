"""
Script untuk menjalankan test validasi DSL dan menampilkan output
"""
import subprocess
import sys

test_files = [
    ("TEST 1: VALIDASI RENTANG TANGGAL", "examples\\test_error_tanggal.dsl"),
    ("TEST 2: VALIDASI DURASI AKTIVITAS", "examples\\test_error_durasi.dsl"),
    ("TEST 3: VALIDASI WAKTU TRANSPORTASI", "examples\\test_error_transportasi.dsl"),
    ("TEST 4: VALIDASI WAKTU AKOMODASI", "examples\\test_error_akomodasi.dsl"),
    ("HAPPY PATH: File VALID (Bandung)", "examples\\bandung.dsl"),
]

print("=" * 80)
print(" DEMONSTRASI SISTEM VALIDASI - TRAVELPLAN DSL")
print("=" * 80)
print()

for title, file_path in test_files:
    print("\n" + "=" * 80)
    print(f">>> {title}")
    print("=" * 80)
    print(f"File: {file_path}\n")
    
    # Run main.py dengan file test
    result = subprocess.run(
        [sys.executable, "main.py", file_path],
        capture_output=True,
        text=True,
        encoding='utf-8',
        errors='replace'
    )
    
    # Print output
    if result.stdout:
        print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    
    # Status
    if result.returncode == 0:
        print("\n✅ STATUS: SUKSES (Exit Code 0)")
    else:
        print(f"\n❌ STATUS: GAGAL (Exit Code {result.returncode})")
    
    print()

print("\n" + "=" * 80)
print(" TESTING SELESAI")
print("=" * 80)
