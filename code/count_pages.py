import fitz
import os

BOOK_DIR = "../books/books-1"

total_pages = 0

for filename in os.listdir(BOOK_DIR):

    if filename.endswith(".pdf"):

        pdf = fitz.open(
            os.path.join(
                BOOK_DIR,
                filename
            )
        )

        pages = len(pdf)

        total_pages += pages

        print(
            f"{filename}: {pages}"
        )

print()
print(
    f"Total Pages: {total_pages}"
)