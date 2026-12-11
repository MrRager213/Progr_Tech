class MovieSession:
    def __init__(self, time, movie, hall):
        self.time = time
        self.movie = movie
        self.hall = hall

    def __str__(self):
        return self.time + " — " + self.movie + ", зал " + str(self.hall)


class ScheduleIterator:
    def __init__(self, sessions):
        self.sessions = sessions
        self.position = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.position >= len(self.sessions):
            raise StopIteration
        session = self.sessions[self.position]
        self.position += 1
        return session


class CinemaSchedule:
    def __init__(self):
        self.sessions = []

    def add_session(self, session):
        self.sessions.append(session)

    def __iter__(self):
        return ScheduleIterator(self.sessions)
