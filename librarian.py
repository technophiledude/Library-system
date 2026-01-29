from person import Person

class Librarian(Person):
    def __init__(self, person_id, name):
        super().__init__(person_id, name)

    def get_role(self):
        return "Librarian"
