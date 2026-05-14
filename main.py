from database import engine, Base, SessionLocal
from models import Author, Post, Category, Tag
from sqlalchemy.orm import joinedload

Base.metadata.create_all(engine)

session = SessionLocal()

try:
    if not session.query(Author).first():
        yangi_author = Author(name="Azizbek", bio="Python backend dasturchi")
        yangi_category = Category(name="IT va Texnologiyalar")
        
        tag1 = Tag(name="#Python")
        tag2 = Tag(name="#SQLAlchemy")

        yangi_post = Post(
            title="SQLAlchemy 2.0 Haqida",
            content="Bu versiyada Mapped orqali modellar yozish ancha osonlashdi.",
            author=yangi_author,
            category=yangi_category
        )

        yangi_post.tags.append(tag1)
        yangi_post.tags.append(tag2)

        session.add_all([yangi_author, yangi_category, tag1, tag2, yangi_post])
        session.commit()

    mualliflar = session.query(Author).options(joinedload(Author.posts).joinedload(Post.tags)).all()

    print("--- BAZADAN O'QILGAN MA'LUMOTLAR ---")
    for author in mualliflar:
        print(f"Muallif: {author.name} | Bio: {author.bio}")
        for post in author.posts:
            print(f"  └─ Post: {post.title}")
            print(f"     ├─ Kategoriya: {post.category.name}")
            teglar_shunchaki = [t.name for t in post.tags]
            print(f"     └─ Teglar: {', '.join(teglar_shunchaki)}")

except Exception as error:
    session.rollback()
    print(f"Xatolik yuz berdi: {error}")

finally:
    session.close()