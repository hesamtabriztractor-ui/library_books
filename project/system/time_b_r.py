import datetime
class Time:
    @staticmethod
    def today():
        now = datetime.datetime.now().strftime("%Y-%m-%d")
        return now
