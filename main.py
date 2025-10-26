from fastapi import FastAPI, Query

app = FastAPI()

# Sample dataset
movies = [
    {"id": 1, "title": "Inception", "year": 2010, "genre": "Sci-Fi"},
    {"id": 2, "title": "The Dark Knight", "year": 2008, "genre": "Action"},
    {"id": 3, "title": "Interstellar", "year": 2014, "genre": "Sci-Fi"},
    {"id": 4, "title": "Parasite", "year": 2019, "genre": "Thriller"},
    {"id": 5, "title": "The Shawshank Redemption", "year": 1994, "genre": "Drama"},
]

@app.get("/movies")
def get_movie(title: str = Query(None, description="Movie title to search for")):
    if not title:
        return {"error": "Please provide a 'title' query parameter, e.g. /movies?title=Inception"}
    
    for movie in movies:
        if movie["title"].lower() == title.lower():
            return {"result": movie}
    
    return {"message": f"No movie found with title '{title}'"}

