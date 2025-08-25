import fitz  # PyMuPDF

# Open the PDF
pdf_document = "Passport_Updated.pdf"
doc = fitz.open(pdf_document)

# Loop through pages and save as PNG
for page_num in range(len(doc)):
    page = doc[page_num]
    pix = page.get_pixmap(dpi=300)  # 300 DPI for good quality
    output = f"page_{page_num+1}.png"
    pix.save(output)
    print(f"Saved {output}")

print("Conversion completed.")
# Ensure you have PyMuPDF installed: pip install PyMuPDF