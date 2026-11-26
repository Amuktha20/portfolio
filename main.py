from fastapi import FastAPI,Request,Form,Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import  Session
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from database import engine,Base,get_db
from models import Contact

Base.metadata.create_all(bind=engine)

app=FastAPI()

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

templates=Jinja2Templates(directory="templates")

@app.get("/")
def home(request: Request):
    theme = request.cookies.get("theme", "light")
    if theme not in ["light", "dark"]:
        theme = "light"
    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={
            "theme": theme
        }
    )
@app.get("/about")
def about (request:Request):
    return templates.TemplateResponse(
        request=request,
        name="about.html"
    )
@app.get("/skills")
def skills(request:Request):
    return templates.TemplateResponse(
        request=request,
        name="skills.html"
    )
@app.get("/projects")
def projects(request:Request):
    return templates.TemplateResponse(
        request=request,
        name="project.html"
    )
@app.get("/contact")
def contact(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="contact.html"
    )
@app.post("/contact")
def submit_contact(
    name: str = Form(...),
    email: str = Form(...),
    subject: str = Form(...),
    message: str = Form(...),
    db: Session = Depends(get_db)
): 
    new_contact = Contact(
        name=name,
        email=email,
        subject=subject,
        message=message
        )
    db.add(new_contact)
    db.commit()
    db.refresh(new_contact)

    return RedirectResponse(
        url="/contact",
        status_code=303
        )
@app.post("/theme")
def change_theme(theme: str = Form(...)):
    if theme not in ["light", "dark"]:
        theme = "light"
    response = RedirectResponse(
        url="/",
        status_code=303
    )
    response.set_cookie(
        key="theme",
        value=theme,
        max_age=60 * 60 * 24 * 30,
    )
    return response
