from app.core.config import get_settings
from qdrant_client import AsyncQdrantClient

settings = get_settings()


def create_qdrant_client() -> AsyncQdrantClient:
    return AsyncQdrantClient(url=settings.qdrant_url)

async def check_qdrant_connection(client: AsyncQdrantClient):
    result = await client.get_collections()
    return result