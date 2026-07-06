class BaseModel:

    def save(self):
        print("saving")


class User(BaseModel):

    def __init__(self, email):
        self.email = email
        self.active = True


    def deactivate(self):
        self.active = False