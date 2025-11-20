from fpdf import FPDF

def generate_tax_pdf(data, filename="steuerbericht.pdf"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt="Steuerbericht", ln=True, align="C")
    pdf.ln(10)

    for key, value in data.items():
        pdf.cell(200, 10, txt=f"{key}: {value:.2f} EUR", ln=True)

    pdf.output(filename)
    return filename
