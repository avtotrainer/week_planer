# გაკვეთილი 3 — if/else: გვიანდება თუ არა?
from datetime import datetime
fmt = "%H:%M"
start = input("აქტივობის დაწყების დრო (HH:MM): ")
now_str = input("ახლა რომელი დროა (HH:MM)? ")
try:
    start_t = datetime.strptime(start, fmt)
    now_t = datetime.strptime(now_str, fmt)
    diff = (start_t - now_t).total_seconds() / 60
    if now_t > start_t:
        print("გაგვიანდება! სწრაფად იჩქარე!")
    elif diff <= 10 and diff > 0:
        print("ძალიან იჩქარე! 10 წთ-ზე ნაკლები დაგრჩა.")
    elif now_t == start_t:
        print("ზუსტად დროზე ხარ!")
    else:
        print("კარგ დროსে ხარ, შეგიძლია მშვიდად მოემზადო.")
except ValueError:
    print("გთხოვ სწორი ფორმატი მიუთითო, მაგალითად 08:30")
