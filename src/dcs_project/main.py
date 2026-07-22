import multiprocessing as mp

from dcs_project.fetch import fetch_text
from dcs_project.gcs_upload import upload_json_to_gcs
from dcs_project.mapreduce import map_chunk, partition_text, reduce_counts, shuffle

GUTENBERG_URL: str = "https://www.gutenberg.org/files/84/84-0.txt"
BUCKET_NAME: str = "bojan-mapreduce-demo"
BLOB_NAME: str = "frankenstein_word_frequencies.json"


def run_pipeline(
    url: str = GUTENBERG_URL,
    bucket_name: str = BUCKET_NAME,
    blob_name: str = BLOB_NAME,
) -> str:
    text = fetch_text(url)
    num_splits = mp.cpu_count()
    chunks = partition_text(text, num_splits)
    with mp.Pool(processes=num_splits) as pool:
        mapped_results = pool.map(map_chunk, chunks)
    grouped = shuffle(mapped_results)
    reduced = reduce_counts(grouped)
    sorted_reduced = dict(sorted(reduced.items(), key=lambda item: item[1], reverse=True))
    return upload_json_to_gcs(sorted_reduced, bucket_name, blob_name)


def main() -> None:
    gcs_uri = run_pipeline()
    print(gcs_uri)


if __name__ == "__main__":
    main()
