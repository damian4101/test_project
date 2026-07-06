from payments.gateway import PaymentGateway


class PaymentService:


    def __init__(self):

        self.gateway = PaymentGateway()



    def charge(self, user, amount):

        if user.active:

            self.gateway.pay(
                amount
            )

            return True

        return False