from fpdf import FPDF


class PDF(FPDF):
    def header(self):
        self.set_font("helvetica", "B", 45)
        self.cell(0, 50, "CS50 Shirtificate", align="C")


def main():
    name = input("Name: ")

    pdf = PDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=False)
    pdf.add_page()

    # Center shirtificate.png horizontally (A4 is 210mm wide)
    pdf.image("shirtificate.png", x=15, y=70, w=180)

    # Add overlay text in white, centered over the shirt
    pdf.set_font("helvetica", "B", 24)
    pdf.set_text_color(255, 255, 255)
    pdf.set_y(140)
    pdf.cell(0, 10, f"{name} took CS50", align="C")

    pdf.output("shirtificate.pdf")


if __name__ == "__main__":
    main()
