class Subscriber:
    def __init__(self, name, sub_id, fee, category):
        self.name = name
        self.sub_id = sub_id
        self.fee = fee
        self.category = category

    def display(self):
        print("Name:", self.name)
        print("Subscription ID:", self.sub_id)
        print("Subscription Fee:", self.fee)
        print("Category:", self.category)
        print("----------------------")


class Agency:
    def __init__(self):
        self.subscribers = []

    def add_subscriber(self, subscriber):
        self.subscribers.append(subscriber)

    def display_all(self):
        print("\nNEWSPAPER SUBSCRIPTION DETAILS")
        print("==============================")

        for subscriber in self.subscribers:
            subscriber.display()


# Main Program
agency = Agency()

s1 = Subscriber("priya", 101, 1200, "Annual")
s2 = Subscriber("raj", 102, 800, "Half-Yearly")
s3 = Subscriber("Riya", 103, 150, "Monthly")

agency.add_subscriber(s1)
agency.add_subscriber(s2)
agency.add_subscriber(s3)

agency.display_all()