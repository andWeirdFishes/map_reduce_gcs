import io
import json

from google.cloud import storage


def upload_json_to_gcs(data: dict[str, int], bucket_name: str, blob_name: str) -> str:
    buffer = io.BytesIO()
    buffer.write(json.dumps(data, indent=2, ensure_ascii=False).encode("utf-8"))
    buffer.seek(0)
    client = storage.Client()
    bucket = client.bucket(bucket_name)
    blob = bucket.blob(blob_name)
    blob.upload_from_file(buffer, content_type="application/json")
    return f"gs://{bucket_name}/{blob_name}"
