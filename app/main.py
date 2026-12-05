import logging
from time import perf_counter

from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware

from app.api.routers.book_routers import router as book_router
from app.api.routers.category_routers import router as category_router
from app.core.config import get_settings
from app.core.logging import configure_logging

configure_logging()
settings = get_settings()
app = FastAPI()
logger = logging.getLogger("app.middleware")


app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

# Мидлвейр для подсчета кол-ва запросов
request_count = 0


@app.middleware("http")
async def col_requests(request: Request, call_next) -> Response:
    global request_count

    # Пропускаем служебные запросы Swagger и favicon
    if not (
        request.url.path.startswith("/docs")
        or request.url.path.startswith("/openapi.json")
        or request.url.path == "/favicon.ico"
    ):
        request_count += 1
        print(f"Реальный запрос №{request_count}: {request.method} {request.url.path}")

    response = await call_next(request)
    # Добавляем заголовок только для реальных запросов
    if "X-Request-Number" not in response.headers and request_count > 0:
        response.headers["X-Request-Number"] = str(request_count)

    return response


@app.middleware(
    "http"
)  # log_requests выполнится до и после обработки каждого HTTP-запроса
async def log_requests(request: Request, call_next) -> Response:
    print("----> МИДДЛВАРЬ ПО ЛОГАМ НАЧАЛА РАБОТУ")
    started_at = perf_counter()
    try:
        response: Response = await call_next(request)  # Работа самого эндпоинта
    except Exception:
        duration_ms = (perf_counter() - started_at) * 1000
        logger.exception(
            "Request failed: %s %s completed_in=%.2fms",
            request.method,
            request.url.path,
            duration_ms,
        )
        raise

    duration_ms = (perf_counter() - started_at) * 1000
    logger.info(
        "%s %s -> %s (%.2f ms)",
        request.method,
        request.url.path,
        response.status_code,
        duration_ms,
    )
    return response


app.include_router(book_router)
app.include_router(category_router)
