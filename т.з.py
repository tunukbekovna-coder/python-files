import datetime
import os
FIRST_HOUR_PRICE = 100
NEXT_HOUR_PRICE = 50
FILE_NAME = "parking_base.txt"
def load_data():
    data = {}
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split("|")
                if len(parts) == 3:
                    tid, car, entry = parts
                    data[tid] = {"car": car, "entry": entry}
    return data
def save_data(data):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        for tid, info in data.items():
            f.write(f"{tid}|{info['car']}|{info['entry']}\n")
active_tickets = load_data()
while True:
    print("\n1. выдача талона")
    print("2. сдача талона")
    choice = input("Выберите действие: ")
    if choice == "1":
        car_number = input("введите номер машины: ").upper()
        if not car_number:
            print("Ошибка: номер пуст")
            continue
        ticket_id = datetime.datetime.now().strftime("%H%M%S")
        entry_time_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        active_tickets[ticket_id] = {"car": car_number, "entry": entry_time_str}
        save_data(active_tickets)
        print("\nвывод:")
        print("талон выдан:")
        print(f"номер талона: {ticket_id}")
        print(f"номер машины: {car_number}")
        print(f"время заезда: {entry_time_str}")
    elif choice == "2":
        ticket_id = input("введите номер талона: ")
        if ticket_id in active_tickets:
            info = active_tickets[ticket_id]
            entry_time = datetime.datetime.strptime(info['entry'], "%Y-%m-%d %H:%M:%S")
            exit_time = datetime.datetime.now()
            exit_time_str = exit_time.strftime("%Y-%m-%d %H:%M:%S")
            duration = exit_time - entry_time
            hours = int(duration.total_seconds() // 3600) + (1 if duration.total_seconds() % 3600 > 0 else 0)
            if hours < 1: hours = 1
            price = FIRST_HOUR_PRICE + (hours - 1) * NEXT_HOUR_PRICE if hours > 1 else FIRST_HOUR_PRICE
            print("\nВывод:")
            print(f"Талон принят.")
            print(f"Номер машины: {info['car']}")
            print(f"Время заезда: {info['entry']}")
            print(f"Время выезда: {exit_time_str}")
            print(f"Время нахождения: {hours} ч")
            print(f"К оплате: {price} сом")
            del active_tickets[ticket_id]
            save_data(active_tickets)
        else:
            print("Ошибка: талон не найден")