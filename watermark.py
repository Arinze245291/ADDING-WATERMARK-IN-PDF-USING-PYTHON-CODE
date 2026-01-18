import PyPDF2

template = PyPDF2.PdfReader(open("Original_file.pdf", "rb"))
watermark = PyPDF2.PdfReader(open("The_watermark_file.pdf", "rb"))
output = PyPDF2.PdfWriter()

for i in range(len(template.pages)):
    page = template.pages[i]
    page.merge_page(watermark.pages[0])
    output.add_page(page)

with open("the_name_of_the_new_watermarked_file.pdf", "wb") as file:
    output.write(file)
