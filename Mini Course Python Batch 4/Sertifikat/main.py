# 1. Import library yang dibutuhkan
import openpyxl
from docxtpl import DocxTemplate

# 2. Load file excel agar bisa dibaca oleh python
# Ini diganti
file_excel = "D:\Mini Course Python Batch 4\Sertifikat\data_certif.xlsx"
load = openpyxl.load_workbook(file_excel)

# 3. Cek sheet yang aktif dalam excel
sheet = load.active
print(sheet)

# 4. Ambil semua nilai dari dalam sheet dalam bentuk list
ambil_data = list(sheet.values)
print(ambil_data)

# 5. Load dokumen template
# Ini diganti
file_doc = DocxTemplate("D:\Mini Course Python Batch 4\Sertifikat\certificate.docx")
print(file_doc)

# 6. Looping data dalam excel ke file dokumen
for data in ambil_data[1:]:

    # Ini diganti
    file_doc.render({
        "nama_peserta": data[0],
        "nama_lembaga": data[1],
    })

    # 7. Simpan file dokumen ke komputer kita
    file_doc.name = f"Sertifikat dari {data[1]} untuk {data[0]}.docx"
    file_doc.save(file_doc.name)