import openpyxl
from docxtpl import DocxTemplate
from datetime import datetime

# =====================
# Helper Functions
# =====================

def safe_str(value):
    """Ubah None menjadi string kosong"""
    return "" if value is None else value

def format_date(value):
    """Format tanggal dari Excel"""
    if isinstance(value, datetime):
        return value.strftime("%d %B %Y")
    return safe_str(value)

def format_rupiah(value):
    """Format angka ke Rupiah"""
    if value is None:
        return ""
    return f"Rp. {value:,.0f}".replace(",", ".")

def format_tax(value):
    """Format pajak ke persen"""
    if value is None:
        return ""
    return f"{value}%"

# =====================
# Load Excel
# =====================

file_excel = r"D:\Mini Course Python Batch 4\Project\data.xlsx"
load = openpyxl.load_workbook(file_excel, data_only=True)
sheet = load.active

ambil_data = list(sheet.values)

# =====================
# Load Template DOCX
# =====================

template_path = r"D:\Mini Course Python Batch 4\Project\invoice.docx"

# =====================
# Generate Invoice
# =====================

for data in ambil_data[1:]:
    doc = DocxTemplate(template_path)

    doc.render({
        "DATE": format_date(data[0]),
        "NAMA": safe_str(data[1]),
        "ALAMAT": safe_str(data[2]),
        "POS": safe_str(data[3]),
        "NOTE": safe_str(data[4]),
        "INVOICE": safe_str(data[5]),

        "Q_SATU": safe_str(data[6]),
        "PRODUCT_SATU": safe_str(data[7]),
        "PRICE_SATU": format_rupiah(data[8]),
        "TOTAL_SATU": format_rupiah(data[9]),

        "Q_DUA": safe_str(data[10]),
        "PRODUCT_DUA": safe_str(data[11]),
        "PRICE_DUA": format_rupiah(data[12]),
        "TOTAL_DUA": format_rupiah(data[13]),

        "SUBTOTAL": format_rupiah(data[14]),
        "TAX": format_tax(data[15]),
        "HANDLING": format_rupiah(data[16]),
        "TOTAL": format_rupiah(data[17])
    })

    file_name = f"Invoice ke {data[5]} PT ABC.docx"
    doc.save(file_name)

    print(f"Berhasil membuat: {file_name}")
