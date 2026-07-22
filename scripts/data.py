import time, requests, re, json
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import os

# Stopwatch
start_time = time.perf_counter()

# Download
url = "https://guts.github.io/files/45/45-0.txt"
text = requests.get(url).text

# Metrics before filter
words_raw = re.findall(r'\b[a-zA-Z]+\b', text.lower())
total_words = len(words_raw)

# MapReduce simulation / Stopwords
stopwords = {"the", "and", "i", "to", "of", "a", "my", "in", "was", "that", "with", "had", "he", "you", "it", "his", "as", "her", "for", "not"}
filtered_words = [w for w in words_raw if w not in stopwords]
unique_words = len(set(filtered_words))

end_time = time.perf_counter()
execution_time = (end_time - start_time) * 1000

print(f"--- РЕЗУЛТАТИ ЗА ТРУДОТ ---")
print(f"5. Вкупно зборови во изворниот текст: {total_words:,}")
print(f"6. Уникатни зборови по reduce + stopword: {unique_words:,}")
print(f"7. Време на извршување: {execution_time:.2f} ms")
