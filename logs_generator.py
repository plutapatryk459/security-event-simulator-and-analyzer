from datetime import datetime, timedelta
import random

users = ["admin", "patryk", "paweł", "aneta"]

users_ip = [f"192.168.0.{i}" for i in range(1, 20)]

event_id = [4624, 4625]


def generate_logs():
    event = random.choice(event_id)

    if event == 4624:
        level = "Information"
        message = "Successful logon"
    else:
        level = "Error"
        message = "Failed logon"

    return {
        "Date": datetime.now() + timedelta(minutes=5),
        "EventID": event,
        "Level": level,
        "User": random.choice(users),
        "IP": random.choice(users_ip),
        "Action": "login",
        "Message": message
    }


def brute_force_generator():
    logs = []
    target_users = ["admin", "root"]
    target_user = random.choice(target_users)
    ip = random.choice(users_ip)

    start_attack = datetime.now()

    for i in range(1, 11):
        formatted_date = (start_attack + timedelta(seconds=i)).strftime("%Y-%m-%d %H:%M:%S")

        logs.append({
            "Date": formatted_date,
            "EventID": 4625,  # tylko FAIL
            "Level": "Error",
            "User": target_user,
            "IP": ip,
            "Action": "login",
            "Message": "Failed logon"
        })

    return logs


def make_it_readable(logs):
    return (
        f"Date: {logs['Date']}\n"
        f"EventID: {logs['EventID']}\n"
        f"Level: {logs['Level']}\n"
        f"User: {logs['User']}\n"
        f"IP: {logs['IP']}\n"
        f"Action: {logs['Action']}\n"
        f"Message: {logs['Message']}\n"
        f"------------------------\n"
    )




current_time = datetime.now()

normal_logs = []

log_1 = brute_force_generator()

for i in range(20):
    new_log = generate_logs()
    random_minutes = random.randint(60, 120)
    current_time_1 = current_time + timedelta(minutes=random_minutes)
    new_log["Date"] = current_time_1.strftime('%Y-%m-%d %H:%M:%S')
    normal_logs.append(new_log)



all_logs = normal_logs + log_1
all_logs.sort(key=lambda x: x["Date"])


with open("security_logs.txt", "w", encoding="UTF-8") as file:
    file.write(" LOGI SYSTEMOWE \n\n")
    for i in all_logs:
        file.write(make_it_readable(i))

