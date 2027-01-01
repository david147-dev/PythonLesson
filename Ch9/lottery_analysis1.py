from random import choice

possibilities = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 'a', 'b', 'c', 'd', 'e')
my_ticket = [3, 7, 'a', 'e']


def check_ticket(winning_ticket, my_ticket):
    """လက်မှတ်နှစ်စောင်မှာ item တွေ တူမတူ စစ်သည် (အစီအစဉ် အရေးမကြီး)"""
    # ၁။ item အရေအတွက် မတူရင် ချက်ချင်း False
    if len(winning_ticket) != len(my_ticket):
        return False

    # ၂။ my_ticket ထဲက item တိုင်း winning_ticket ထဲမှာ ရှိရမယ်
    for item in my_ticket:
        if item not in winning_ticket:
            return False      # တစ်ခုမရှိတာနဲ့ မပေါက်ပါ

    # ၃။ အားလုံးရှိရင် ပေါက်ပါတယ်
    return True


attempts = 0

while True:
    attempts += 1

    winning_ticket = []
    while len(winning_ticket) < 4:
        pulled_item = choice(possibilities)
        if pulled_item not in winning_ticket:
            winning_ticket.append(pulled_item)

    if check_ticket(winning_ticket, my_ticket):   # set() အစား function ကိုသုံးသည်
        break

print(f"My ticket: {my_ticket}")
print(f"Winning ticket: {winning_ticket}")
print(f"It took {attempts:,} draws for my ticket to win!")