from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database.qdrant import check_qdrant_connection,create_qdrant_client


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    client = None
    try:
        client = create_qdrant_client()
        app.state.qdrant = client
        await check_qdrant_connection(client=client)   
        yield
    finally:
        if client is not None:
            await client.close()
        


app = FastAPI(lifespan=lifespan)