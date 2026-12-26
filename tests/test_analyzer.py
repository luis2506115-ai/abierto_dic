import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from analyzer.text_analyzer import(
    count_words,
    count_characters,
    count_sentences,
    count_paragraphs,
    longest_word,
)


def test_count_words():
    text = "Hola Mundo"
    assert count_words(text) == 2


def test_count_characters():
    text = "Hola Mundo"
    assert count_characters(text) == 10


def test_count_sentences():
    text = "Hola Mundo. Esto es una prueba."
    assert count_sentences(text) == 2

def test_longest_word():
    text = "Hola Mundo de programación"
    assert longest_word(text) == "programación"

if __name__ == "__main__":
    print("Ejecutando pruebas")
    test_count_words()
    test_count_characters()
    test_count_sentences()
    test_longest_word()
    print("Todas las pruebas pasaron exitosamente :D")
    
    
    