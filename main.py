from fastapi import FastAPI, Depends, HTTPException,Query
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Sessionlocal
from sqlalchemy.orm import Session
from auth import create_token,verify_token
import models, schemas

models.Base.metadata.create_all(bind=engine)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)


def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/login")
def login():

    return {"access_token": create_token({"user":"admin"}),
            "token_type":"bearer"}


@app.get("/")
def home():
    return {"message": "Blog Api started"}


@app.post("/blog", response_model=schemas.BlogResponse)
def create_blog(
    blog: schemas.BlogCreate,
    db: Session = Depends(get_db),
    user = Depends(verify_token)
):
    new_blog = models.Blog(
        title=blog.title,
        content=blog.content
    )

    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)

    return new_blog


@app.get("/blogs")
def get_blogs(limit:int=Query(2,ge=1,le=100,description="How many Blogs on 1 page(1 to 100)"),
              page:int = Query(1,ge=1,description="Which page you want (start from 1)"),
              search:str = Query(default=""),
              db: Session = Depends(get_db) 
              ):
    query = db.query(models.Blog)
    if search:
        query = query.filter(models.Blog.title.ilike(f"%{search}%"))
    total = query.count()   
    skip = (page-1)*limit
    blogs = query.offset(skip).limit(limit).all() 
    return {
        "page": page,
        "limit": limit,
        "total": total,
        "blogs": blogs
    }
    

@app.get("/blogs/{id}",response_model=schemas.BlogResponse)
def get_dataId(id:int,db:Session = Depends(get_db)):
    blog_data = db.query(models.Blog).filter(models.Blog.id==id).first()
    if not blog_data:
        raise HTTPException(status_code=404, detail="Blog Not Found")
    return blog_data

@app.put("/blogs/{id}",response_model=schemas.BlogResponse)
def Update_blog(id:int,blog:schemas.BlogCreate,db:Session = Depends(get_db),user = Depends(verify_token)):
    existing_data = db.query(models.Blog).filter(models.Blog.id==id).first()
    if not existing_data:
        raise HTTPException(status_code=404, detail="Blog Not Found")
    existing_data.title = blog.title
    existing_data.content = blog.content
    db.commit()
    return existing_data

@app.delete("/blogs/{id}" ) 
def delete_blog(id:int,db:Session = Depends(get_db),user = Depends(verify_token) ):
    blog_data = db.query(models.Blog).filter(models.Blog.id==id).first()
    if not blog_data:
        raise HTTPException(status_code=404, detail="Blog Not Found")
    db.delete(blog_data)
    db.commit()

    return{
        "message":"Blog Sucessfuly Deleted"
    }
