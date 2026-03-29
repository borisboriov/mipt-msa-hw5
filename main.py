import re
import requests

def get_text(url):
    response = requests.get(url)
    return response.text

def count_word_frequencies(text, words_to_count):
    counts = {}
    for m in re.finditer(r'\S+', text):
        w = m.group()
        if w in words_to_count:
            counts[w] = counts.get(w, 0) + 1
    return {word: counts.get(word, 0) for word in words_to_count}

def main():
    words_file = "words.txt"
    url = "https://eng.mipt.ru/why-mipt/"

    with open(words_file, 'r') as file:
        words_to_count = {w for line in file if (w := line.strip())}

    text = get_text(url)
    frequencies = count_word_frequencies(text, words_to_count)

    print(frequencies)

if __name__ == "__main__":
    main()