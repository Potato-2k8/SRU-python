total_steps = 0

for day in range(1, 8):
    steps = int(input(f"Enter steps for day {day}: "))
    total_steps += steps

print("Total steps walked in a week =", total_steps)