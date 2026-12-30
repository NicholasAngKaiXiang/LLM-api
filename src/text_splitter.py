#This file is to split the pdf into chunks because LLMs cannot process long pdfs

def split_text_into_chunks(pages, chunk_size=800, overlap=150):
    chunks = []

    for page in pages:
        text = page["text"]
        start = 0

        while start < len(text):
            end = start + chunk_size

            chunk = {
                "page": page["page"],
                "text": text[start:end]
            }

            chunks.append(chunk)
            start += chunk_size - overlap

    return chunks