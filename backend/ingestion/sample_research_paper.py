
import pymupdf

pdf = pymupdf.open()

page1 = pdf.new_page()
page1.insert_text(
    (50, 80),
    "Sample Research Paper\n\n"
    "Title: Artificial Intelligence in Healthcare\n\n"
    "Artificial Intelligence helps doctors analyze medical data.\n"
    "Machine Learning can support disease prediction."
)

page2 = pdf.new_page()
page2.insert_text(
    (50, 80),
    "Page 2\n\n"
    "Deep Learning is used in medical image analysis.\n"
    "AI systems can help improve healthcare decisions."
)

pdf.save("sample_research_paper.pdf")
pdf.close()

print("Sample research paper PDF created successfully!")
