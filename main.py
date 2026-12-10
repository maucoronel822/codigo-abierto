from analyzer.text_analyzer import (
    count_words,
    count_characters,
    count_sentences,
    count_paragraphs,
    longest_word,
    longest_sentences,
    longest_paragraphs,
)

text = """
Lorem ipsum dolor sit amet, consectetur adipiscing elit. 

Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. 

Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. 

Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. 

Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum."
"""

print("Número de palabras:", count_words(text))
print("Número de caracteres:", count_characters(text))
print("Número de oraciones:", count_sentences(text))
print("Número de párrafos:", count_paragraphs(text))
print("Palabra más larga:", longest_word(text))
print("Oraciones más largas:", longest_sentences(text))
print("Párrafos más largos:", longest_paragraphs(text))