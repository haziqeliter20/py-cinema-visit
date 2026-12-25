from app.people.customer import Customer
from app.people.cinema_staff import Cleaner
from app.cinema.bar import CinemaBar
from app.cinema.hall import CinemaHall



def cinema_visit(customers: list, hall_number: int, cleaner: str, movie: str):

    customer_objects = []
    for person in customers:
        customer = Customer(name=person["name"], food=person["food"])
        customer_objects.append(customer)
        CinemaBar.sell_product(product=customer.food, customer=customer)

    cleaning_staff = Cleaner(name=cleaner)
    hall = CinemaHall(number =hall_number)
    hall.movie_session(movie_name = movie, customers = customer_objects, cleaning_staff=cleaning_staff)
