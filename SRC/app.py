from sqlalchemy import create_engine, Column, INTEGER, String, Float
from sqlalchemy.orm import declarative_base, session, sessionmaker

engine = create_engine('sqlite:///Movies_IMDB.db', echo=False)
engine.connect()

Base = declarative_base()

class movie_info(Base):
    __tablename__ = "movie_info"
    id = Column(INTEGER, primary_key=True)
    title = Column(String, nullable=False)
    country = Column(String)
    rate = Column(Float)

##############################
class actor_info(Base):
    __tablename__ = "actor_info"
    id = Column(INTEGER, primary_key=True)
    fullname = Column(String, nullable=False)
    age = Column(INTEGER)
    awards = Column(String)

##############################
Base.metadata.create_all(engine)

##############################
st = sessionmaker(bind=engine)
sessionLocal = st()

#obj1 = movie_info(title="spiderman", country="USA", rate=9.3)
#sessionLocal.add(obj1)
#sessionLocal.commit()

#obj2 = movie_info(title="Inception", country="USA", rate=8.0)
#obj3 = movie_info(title="Lion king", country="USA", rate=8.9)
#sessionLocal.add_all([obj2, obj3])
#sessionLocal.commit()

#obj4 = actor_info(fullname="Jennifer lawrence", age=36, awards="Oscar")
#sessionLocal.add(obj4)
#sessionLocal.commit()

# movie_obj = sessionLocal.query(movie_info).filter_by(title="Lion king").first()
# print(movie_obj)
# print(movie_obj.title)
# print(movie_obj.country)
# print(movie_obj.rate)

# movie_obj = sessionLocal.query(movie_info).filter_by(country="USA", title="Lion king").all()
# print(movie_obj)
# for item in movie_obj:
#     print(item.title)
#     print(item.country)
#     print(item.rate)
#     print("*" * 10)

# movie_obj = sessionLocal.query(movie_info).filter(movie_info.rate > 8.0).all()
# print(movie_obj)
# for item in movie_obj:
#     print(item.title)
#     print(item.country)
#     print(item.rate)
#     print("*" * 10)

# movie_obj = sessionLocal.query(movie_info).filter(movie_info.title.like('s%')).all()
# print(movie_obj)
# for item in movie_obj:
#     print(item.title)

# movie_obj = sessionLocal.query(movie_info).filter(movie_info.country.like("%R%")).all()
# print(movie_obj)
# for item in movie_obj:
#     print(item.title)
#     print(item.country)
#     print(item.rate)
#     print("*" * 10)

# movie_obj = sessionLocal.query(movie_info).filter_by(title="spiderman").first()
# if movie_obj != None:
#     movie_obj.rate = 9.9
#     movie_obj.country = "IRI"
#     sessionLocal.commit() 

movie_obj = sessionLocal.query(movie_info).filter_by(title="spiderman").first()
if movie_obj != None:
    sessionLocal.delete(movie_obj)
    sessionLocal.commit()    

    