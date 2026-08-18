# Daily Activity Planner

temperature = int(input("Enter the temperature: "))
rain = input("Is it raining? (yes/no): ")
homework = int(input("How many hours of homework do you have? "))
free_time = int(input("How many hours of free time do you have? "))

# Check homework first
if homework >= 2:
    print("You have a lot of homework. Spend your time studying.")

# If homework is less, check the weather
else:
    if rain == "yes":
        print("It is raining. You can read a book or play an indoor game.")
    else:
        if temperature >= 30:
            print("It is hot outside. You can stay indoors and do a fun activity.")
        else:
            if free_time >= 2:
                print("The weather is nice! You can go outside and play.")
            else:
                print("You have little free time. Try a short activity like drawing.")

print("Your Daily Activity Planner is complete!")