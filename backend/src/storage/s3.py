from pathlib import PurePosixPath
from uuid import UUID
import boto3


class ObjectStorage:
    def __init__(
        self, endpoint: str, access_key: str, secret_key: str, bucket: str = "atlas-documents"
    ):
        self.client = boto3.client(
            "s3",
            endpoint_url=endpoint,
            aws_access_key_id=access_key,
            aws_secret_access_key=secret_key,
        )
        self.bucket = bucket

    def key_for(self, tenant_id: UUID, document_id: UUID, filename: str) -> str:
        safe_name = PurePosixPath(filename).name
        return f"{tenant_id}/{document_id}/{safe_name}"

    def put(self, key: str, content: bytes, content_type: str = "application/octet-stream") -> None:
        self.client.put_object(Bucket=self.bucket, Key=key, Body=content, ContentType=content_type)

    def get(self, key: str) -> bytes:
        return self.client.get_object(Bucket=self.bucket, Key=key)["Body"].read()
