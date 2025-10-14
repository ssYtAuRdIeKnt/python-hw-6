from fastapi import FastAPI, Query
from fastapi.staticfiles import StaticFiles
from routers.workouts import router as workouts_router
from routers.status import router as status_router
from routers.security import router as security_router, secure_router

# Part 1: basic app
app = FastAPI(title="HW-6")

# Part 1: /hello
@app.get("/hello")
def hello() -> str:
    return "Hello, world!"

# Part 2: path param
@app.get(
    "/greet/{name}",
    summary="Greet by name",
    description="Returns a greeting for the provided name."
)
def greet(name: str) -> str:
    return f"Hello, {name}!"

# Part 2: query param
@app.get(
    "/square",
    summary="Square a number",
    description="Squares the required integer 'number' query parameter."
)
def square(number: int = Query(..., description="Integer to square")) -> int:
    return number * number

# Part 4: routers (domain + status)
app.include_router(workouts_router)
app.include_router(status_router)

# Part 7: secure routers
app.include_router(security_router)
app.include_router(secure_router)

# Part 6: static for templates
app.mount("/static", StaticFiles(directory="static"), name="static")