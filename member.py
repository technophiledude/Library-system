from person import Person

class Member(Person):
    def __init__(self, person_id, name):
        super().__init__(person_id, name)
        self.borrowed_books = []

    def get_role(self):
        return "Library Member"


