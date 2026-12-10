def count_words(text):
    return len(text.split())

def count_characters(text):
    return len(text)

def count_sentences(text):
    sentences = text.split(".")
    sentences = [s for s in sentences if s.strip()]
    return len(sentences)

def count_paragraphs(text):
    paragraphs = text.split("\n\n")
    paragraphs = [p for p in paragraphs if p.strip()]
    return len(paragraphs)

def longest_word(text):
    words = text.split()
    if not words:
        return ""
    longest = max(words, key=len)
    return longest

def longest_sentences(text):
    sentences = text.split(".")
    sentences = [s for s in sentences if s.strip()]
    if not sentences:
        return []
    longest = max(sentences, key=len)
    return [longest]

def longest_paragraphs(text):
    paragraphs = text.split("\n\n")
    paragraphs = [p for p in paragraphs if p.strip()]
    if not paragraphs:
        return []
    longest = max(paragraphs, key=len)
    return [longest]