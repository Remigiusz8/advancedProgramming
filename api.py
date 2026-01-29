from flask import Flask
from flask_restful import Resource, Api
import pandas as pd

movies = pd.read_csv("movies.csv")
links = pd.read_csv("links.csv")
ratings = pd.read_csv("ratings.csv")
tags = pd.read_csv("tags.csv")

moviesList = []
linksList = []
ratingsList = []
tagsList= []

app = Flask(__name__)
api = Api(app)

class HelloWorld(Resource):
    def get(self):
        return {'hello': 'world'}

api.add_resource(HelloWorld, '/')

class Movie():
    def __init__(self, movieId, title, genres):
        self.movieId = movieId
        self.title = title
        self.genres = genres

class MovieRes(Resource):
    def get(self):
        result = []
        for i in moviesList:
            result.append(i.__dict__)
        return result
    
api.add_resource(MovieRes, '/movies')

class Link():
    def __init__(self, movieId, imdbId, tmdbId):
        self.movieId = movieId
        self.imdbId = imdbId
        self.tmdbId = tmdbId

class LinkRes(Resource):
    def get(self):
        result = []
        for i in linksList:
            result.append(i.__dict__)
        return result

api.add_resource(LinkRes, '/links')

class Rating():
    def __init__(self, userId, movieId, rating, timestamp):
        self.userId = userId
        self.movieId = movieId
        self.rating = rating
        self.timestamp = timestamp

class RatingRes(Resource):
    def get(self):
        result = []
        for i in ratingsList:
            result.append(i.__dict__)
        return result

api.add_resource(RatingRes, '/ratings')

class Tag():
    def __init__(self, userId, movieId, tag, timestamp):
        self.userId = userId
        self.movieId = movieId
        self.tag = tag
        self.timestamp = timestamp

class TagRes(Resource):
    def get(self):
        result = []
        for i in tagsList:
            result.append(i.__dict__)
        return result

api.add_resource(TagRes, '/tags')

for index, row in movies.iterrows():
    m = Movie(row["movieId"], row["title"], row["genres"])
    moviesList.append(m)

for index, row in links.iterrows():
    l = Link(row["movieId"], row["imdbId"], row["tmdbId"])
    linksList.append(l)

for index, row in ratings.iterrows():
    r = Rating(row["userId"], row["movieId"], row["rating"], row["timestamp"])
    ratingsList.append(r)

for index, row in tags.iterrows():
    t = Tag(row["userId"], row["movieId"], row["tag"], row["timestamp"])
    tagsList.append(t)

if __name__ == '__main__':
    app.run(debug=True)