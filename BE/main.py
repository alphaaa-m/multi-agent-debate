from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import router as api_router

# Initialize the main FastAPI application wrapper
app = FastAPI(
    title="OpenDebate AI",
    description="An AI-powered debate platform that fosters critical thinking and informed discussions.",
    version="1.0.0",
    license_info={"name": "Muneeb Ashraf"}
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    """
    Health check and welcome endpoint.
    Used to verify the API is up and running.
    """
    return {"message": "Welcome to OpenDebate AI! Engage in meaningful discussions and explore diverse perspectives."}

# Mount the application routes from the api/routes module
app.include_router(api_router, prefix="/api")