# Класс билета
class Ticket:
    def __init__(self, event, user):
        self.event = event
        self.user = user
        self.status = "active"