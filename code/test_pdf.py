import fitz

pdf_file = "../books/books-1/architecting-and-operating-openshift.pdf"

doc = fitz.open(pdf_file)

print(f"Pages: {len(doc)}")

page = doc[0]

text = page.get_text()

print(text[:3000])