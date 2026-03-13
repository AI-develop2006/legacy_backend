from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
# Ensure these imports match your filenames exactly
from app.api.routes import disruptionsroutes, auth 

app = FastAPI(
    title="Agentic AI Supply Chain Backend",
    description="Secured Healer API with RAG and Agentic Workflows",
    version="1.0.0"
)

# Enable CORS for the React Frontend
# Note: For production, replace ["*"] with the specific URL of the React app
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 1. Include Authentication Routes (Sign-up/Login)
app.include_router(
    auth.router, 
    prefix="/api/v1/auth", 
    tags=["Authentication"]
)

# 2. Include Disruption Agent Routes (Secured)
app.include_router(
    disruptionsroutes.router, 
    prefix="/api/v1/disruptions", 
    tags=["Disruptions"]
)

@app.get("/")
async def root():
    return {
        "status": "online",
        "message": "Healer Secure API is Online",
        "docs": "/docs"
    }