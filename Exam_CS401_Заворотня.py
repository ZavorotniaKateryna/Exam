temps = [
    {"date" : "27 жовтня", "morning" : 9, "day" : 10, "evening" : 10, "status" : "Дощ"},
    {"date": "28 жовтня", "morning": 6, "day": 10, "evening": 8, "status": "Хмарно"},
    {"date": "29 жовтня", "morning": 6, "day": 10, "evening": 8, "status": "Хмарно з проясненнями"},
    {"date": "30 жовтня", "morning": 6, "day": 12, "evening": 9, "status": "Хмарно з проясненнями"},
    {"date": "31 жовтня", "morning": 10, "day": 14, "evening": 9, "status": "Хмарно з проясненнями"},
    {"date": "1 листопада", "morning": 5, "day": 10, "evening": 7, "status": "Сонячно"},
    {"date": "2 листопада", "morning": 4, "day": 6, "evening": 5, "status": "Хмарно"},
    {"date": "3 листопада", "morning": 2, "day": 5, "evening": 3, "status": "Хмарно"},
    {"date": "4 листопада", "morning": 2, "day": 4, "evening": 2, "status": "Хмарно"},
    {"date": "5 листопада", "morning": 1, "day": 5, "evening": 2, "status": "Хмарно з проясненнями"},
]

all_days = []

for days in temps:
    summa = 0
    for key in days:
        if key == "morning" or key == "evening" or key == "day":
            summa += int([key])
    student["Середня погода"] = days/ 3

