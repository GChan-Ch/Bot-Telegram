from fastapi import APIRouter
from fastapi import Request

from app.database import get_connection
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from fastapi import Form
from fastapi.responses import RedirectResponse

import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DB = BASE_DIR / "data" / "faq.db"


router = APIRouter()

templates = Jinja2Templates(
    directory="app/admin/templates"
)


@router.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    conn = get_connection()
    # conn = sqlite3.connect("data/faq.db")

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM faq")

    total_faq = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM chat_log")

    total_chat = cursor.fetchone()[0]

    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={
            # "request": request,
            "total_faq": total_faq,
            "total_chat": total_chat
        }
    )


@router.get("/faq", response_class=HTMLResponse)
async def faq(request: Request):

    conn = get_connection()
    # conn = sqlite3.connect()

    cur = conn.cursor()
# try:
    cur.execute("""

        SELECT *

        FROM faq

        ORDER BY id

    """)

    rows = cur.fetchall()
# finally:
    conn.close()

    return templates.TemplateResponse(

        request=request,

        name="faq.html",

        context={

            "title": "FAQ",

            "rows": rows

        }

    )


@router.get("/faq/add", response_class=HTMLResponse)
async def faq_add_form(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="faq_form.html",
        context={
            "title": "Tambah FAQ",
            "faq": None
        }
    )


@router.post("/faq/add")
async def faq_add(
    question: str = Form(...),
    answer: str = Form(...)
):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO faq(question, answer) VALUES (?, ?)",
        (question, answer)
    )

    conn.commit()
    conn.close()

    return RedirectResponse(
        url="/faq",
        status_code=303
    )


@router.get("/faq/edit/{faq_id}", response_class=HTMLResponse)
async def edit_faq(request: Request, faq_id: int):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM faq WHERE id = ?",
        (faq_id,)
    )

    faq = cur.fetchone()

    conn.close()

    if faq is None:
        return RedirectResponse(
            url="/faq",
            status_code=303
        )

    return templates.TemplateResponse(
        request=request,
        name="faq_form.html",
        context={
            "title": "Edit FAQ",
            "faq": faq
        }
    )


@router.post("/faq/edit/{faq_id}")
async def update_faq(
    faq_id: int,
    question: str = Form(...),
    answer: str = Form(...)
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        UPDATE faq
        SET question = ?,
            answer = ?
        WHERE id = ?
        """,
        (
            question,
            answer,
            faq_id
        )
    )

    conn.commit()

    conn.close()

    return RedirectResponse(
        "/faq",
        status_code=303
    )


@router.get("/faq/delete/{faq_id}")
async def delete_faq(faq_id: int):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM faq WHERE id = ?",
        (faq_id,)
    )

    conn.commit()
    conn.close()

    return RedirectResponse(
        url="/faq",
        status_code=303
    )


@router.get("/chatlog", response_class=HTMLResponse)
async def chatlog(request: Request):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            id,
            fullname,
            question,
            answer,
            created_at
        FROM chat_log
        ORDER BY id DESC
    """)

    rows = cur.fetchall()

    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="chatlog.html",
        context={
            "title": "Chat Log",
            "rows": rows
        }
    )
