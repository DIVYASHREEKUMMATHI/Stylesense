from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.database import engine, Base
from backend.routes import auth_routes, recommendation_routes, admin_routes

Base.metadata.create_all(bind=engine)

app = FastAPI(title="GenStyle AI", description="Smart Fashion Recommendation System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_routes.router)
app.include_router(recommendation_routes.router)
app.include_router(admin_routes.router)


@app.get("/api/health")
def health_check():
    return {"status": "healthy", "app": "GenStyle AI"}
