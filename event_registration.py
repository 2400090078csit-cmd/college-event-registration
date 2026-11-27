class Event:
    def __init__(self, name, seat_limit):
        if seat_limit <= 0:
            raise ValueError("Seat limit must be greater than zero.")
        self.name = name
        self.seat_limit = seat_limit
        self.registrations = []
        self.attendance = set()

    def register(self, student_name):
        if student_name in self.registrations:
            return False
        if len(self.registrations) >= self.seat_limit:
            return False
        self.registrations.append(student_name)
        return True

    def mark_attendance(self, student_name):
        if student_name not in self.registrations:
            return False
        self.attendance.add(student_name)
        return True

    def certificate_eligible(self, student_name):
        return student_name in self.attendance


if __name__ == "__main__":
    python_workshop = Event("Python Workshop", 2)
    print("Event:", python_workshop.name)
    print("Registration:", python_workshop.register("Asha"))
    print("Registration:", python_workshop.register("Rahul"))
    print("Registration (full):", python_workshop.register("Priya"))
    python_workshop.mark_attendance("Asha")
    print("Asha eligible for certificate:",
          python_workshop.certificate_eligible("Asha"))
