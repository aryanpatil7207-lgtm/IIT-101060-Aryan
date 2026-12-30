class Movie:
    title: str
    starcast: list[str]
    rating: float = 0.0
    director: str

    def __init__(self, title:str, starcast:list, rating:float):
        self.tilte = title
        self.starcast = starcast
        self.rating = rating

    def display(self):
        print(f"Movie: {self.title}\n{self.starcast}\nRating: {self.rating}")

        m1 = Movie("King", ["SRK"], 3.0)
        m1.display()