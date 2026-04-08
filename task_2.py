class Movies:
    def __init__(self):
        self.movies = []
    
    def add_movie(self, movie):
        self.movies.append(movie)

class Comedy(Movies):
    def add_movie(self, movie):
        super().add_movie(movie)
        return f'Комедии: {self.movies}'

class Drama(Movies):
    def add_movie(self, movie):
        super().add_movie(movie)
        return f'Драмы: {self.movies}'

comedy_movie = Comedy()
result_comedy = comedy_movie.add_movie('Большой куш')
print(result_comedy)

drama_movie = Drama()
result_drama = drama_movie.add_movie('Оружейный барон')
print(result_drama)