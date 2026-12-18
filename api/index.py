from fastapi import FastAPI, Query, HTTPException
from pydantic import BaseModel

app = FastAPI(title="FILMARA API", version="5.0.0")

class Film(BaseModel):
    id: str
    title: str
    year: int
    region: str
    genre: str

FILMS = [Film(id=i,title=t,year=y,region=r,genre=g) for i,t,y,r,g in [
("avatar","Avatar",2009,"international","science-fiction"),
("toy-story","Toy Story",1995,"international","animation"),
("finding-nemo","Finding Nemo",2003,"international","animation"),
("ratatouille","Ratatouille",2007,"international","animation"),
("men-in-black","Men in Black",1997,"international","science-fiction"),
("lotr","The Lord of the Rings",2001,"international","fantasy"),
("wajda","وجدة",2012,"arabic","drama"),
("theeb","ذيب",2014,"arabic","drama"),
("capernaum","كفرناحوم",2018,"arabic","drama"),
("interstellar","Interstellar",2014,"international","science-fiction"),
("inception","Inception",2010,"international","science-fiction"),
("parasite","Parasite",2019,"international","thriller"),
]]

@app.get("/api/health")
def health():
    return {"status":"ok","version":"5.0.0"}

@app.get("/api/films")
def films(q: str = Query("", max_length=150), region: str = "", genre: str = "", offset: int = Query(0,ge=0), limit: int = Query(24,ge=1,le=100)):
    items = [f for f in FILMS if q.casefold() in f.title.casefold() and (not region or f.region == region) and (not genre or f.genre == genre)]
    return {"total":len(items),"items":items[offset:offset+limit]}

@app.get("/api/films/{film_id}")
def detail(film_id: str):
    for film in FILMS:
        if film.id == film_id:
            return film
    raise HTTPException(status_code=404,detail="Film not found")
