# 1. Import library yang dibutuhkan
import openpyxl
from docxtpl import DocxTemplate

# 2. Load file excel agar bisa dibaca oleh python
# Ini diganti
file_excel = "D:\Mini Course Python Batch 4\Project\data.xlsx"
load = openpyxl.load_workbook(file_excel, data_only=True)

# 3. Cek sheet yang aktif dalam excel
sheet = load.active
print(sheet)

# 4. Ambil semua nilai dari dalam sheet dalam bentuk list
ambil_data = list(sheet.values)
print(ambil_data)

# 5. Load dokumen template
# Ini diganti
file_doc = DocxTemplate("D:\Mini Course Python Batch 4\Project\invoice.docx")
print(file_doc)

# 6. Looping data dalam excel ke file dokumen
for data in ambil_data[1:]:

    # Ini diganti
    file_doc.render({
        "DATE": data[0],
        "NAMA": data[1],
        "ALAMAT": data[2],
        "POS": data[3],
        "NOTE": data[4],
        "INVOICE": data[5],
        "Q_SATU": data[6],
        "PRODUCT_SATU": data[7],
        "PRICE_SATU": data[8],
        "TOTAL_SATU": data[9],
        "Q_DUA": data[10],
        "PRODUCT_DUA": data[11],
        "PRICE_DUA": data[12],
        "TOTAL_DUA": data[13],
        "SUBTOTAL": data[14],
        "TAX": data[15],
        "HANDLING": data[16],
        "TOTAL": data[17]
    })

    # 7. Simpan file dokumen ke komputer kita
    file_doc.name = f"Invoice ke {data[5]} PT ABC.docx"
    file_doc.save(file_doc.name)