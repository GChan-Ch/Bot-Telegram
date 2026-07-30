from app.admin.routes import router
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI(title="Telegram FAQ Admin")

templates = Jinja2Templates(directory="app/admin/templates")

app.mount(
    "/static",
    StaticFiles(directory="app/admin/static"),
    name="static"
)


app.include_router(router)
