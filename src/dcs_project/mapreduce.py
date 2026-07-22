import string
from collections import defaultdict
from typing import Iterable

STOPWORDS: frozenset[str] = frozenset(
    {
        "the", "a", "an", "and", "or", "but", "if", "then", "else", "of", "to",
        "in", "on", "at", "by", "for", "with", "about", "against", "between",
        "into", "through", "during", "before", "after", "above", "below",
        "from", "up", "down", "out", "off", "over", "under", "again",
        "further", "is", "are", "was", "were", "be", "been", "being", "have",
        "has", "had", "having", "do", "does", "did", "doing", "will", "would",
        "shall", "should", "can", "could", "may", "might", "must", "this",
        "that", "these", "those", "i", "you", "he", "she", "it", "we", "they",
        "me", "him", "her", "us", "them", "my", "your", "his", "its", "our",
        "their", "as", "not", "no", "so", "than", "too", "very", "just",
        "there", "here", "which", "who", "whom", "what", "when", "where",
        "why", "how", "all", "any", "both", "each", "few", "more", "most",
        "other", "some", "such", "only", "own", "same",
    }
)

_EXTRA_PUNCTUATION: str = "“”‘’—–…"
_TRANSLATOR = str.maketrans("", "", string.punctuation + _EXTRA_PUNCTUATION)


def clean_word(word: str) -> str:
    return word.translate(_TRANSLATOR).lower().strip()


def partition_text(text: str, num_splits: int) -> list[str]:
    words = text.split()
    if num_splits < 1:
        num_splits = 1
    chunk_size = max(1, len(words) // num_splits)
    chunks: list[str] = []
    for i in range(0, len(words), chunk_size):
        chunks.append(" ".join(words[i : i + chunk_size]))
    return chunks


def map_chunk(chunk: str) -> list[tuple[str, int]]:
    pairs: list[tuple[str, int]] = []
    for raw_word in chunk.split():
        word = clean_word(raw_word)
        if word:
            pairs.append((word, 1))
    return pairs


def shuffle(mapped_results: Iterable[list[tuple[str, int]]]) -> dict[str, list[int]]:
    grouped: dict[str, list[int]] = defaultdict(list)
    for pairs in mapped_results:
        for word, count in pairs:
            grouped[word].append(count)
    return grouped


def reduce_counts(
    grouped: dict[str, list[int]], stopwords: frozenset[str] = STOPWORDS
) -> dict[str, int]:
    reduced: dict[str, int] = {}
    for word, counts in grouped.items():
        if word in stopwords:
            continue
        reduced[word] = sum(counts)
    return reduced
