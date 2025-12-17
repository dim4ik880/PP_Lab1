class BookingSystemError(Exception):
    pass

class SoldOutError(BookingSystemError):
    pass

class ItemNotFoundError(BookingSystemError):
    pass

class InvalidActionError(BookingSystemError):
    pass