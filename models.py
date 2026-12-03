from datetime import date
import json


# Bassklass
class Habit:
    def __init__(self, name, description):
        self._name = name
        self._description = description

    def get_name(self):
        return self._name

    def get_description(self):
        return self._description

    def check_in(self):
        raise NotImplementedError

    def get_status(self):
        raise NotImplementedError

    def to_dict(self):
        raise NotImplementedError


# Subklass: daglig vana
class DailyHabit(Habit):
    def __init__(self, name, description, completed_dates=None):
        super().__init__(name, description)
        self._completed_dates = completed_dates or []

    def check_in(self):
        today = str(date.today())

        if today not in self._completed_dates:
            self._completed_dates.append(today)
            return "Incheckning registrerad!"
        return "Du har redan checkat in idag."

    def get_status(self):
        return f"Du har checkat in {len(self._completed_dates)} dagar totalt."

    def to_dict(self):
        return {
            "type": "DailyHabit",
            "name": self._name,
            "description": self._description,
            "completed_dates": self._completed_dates
        }


# Subklass: veckovana
class WeeklyHabit(Habit):
    def __init__(self, name, description, weekly_goal,
                 check_ins=None):
        super().__init__(name, description)
        self._weekly_goal = weekly_goal
        self._check_ins = check_ins or []

    def check_in(self):
        today = str(date.today())

        if today not in self._check_ins:
            self._check_ins.append(today)
            return "Incheckning registrerad!"
        return "Du har redan checkat in idag."

    def get_status(self):
        today = date.today()
        week = today.isocalendar().week
        year = today.isocalendar().year

        count = 0

        for check_date in self._check_ins:
            d = date.fromisoformat(check_date)

            if d.isocalendar().week == week and d.isocalendar().year == year:
                count += 1

        return f"Denna vecka: {count}/{self._weekly_goal} gånger."

    def to_dict(self):
        return {
            "type": "WeeklyHabit",
            "name": self._name,
            "description": self._description,
            "weekly_goal": self._weekly_goal,
            "check_ins": self._check_ins
        }


# Samlingsklass
class HabitManager:
    def __init__(self, filename="habits.json"):
        self._habits = []
        self._filename = filename

    def add_habit(self, habit):
        self._habits.append(habit)

    def get_habits(self):
        return self._habits

    def save(self):
        ...

    def load(self):
        ...