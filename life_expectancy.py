# Creativity: I added a counter to show how many records were processed.
# Creativity: I also let the user search by year and see extra statistics.
# Creativity: I added a conditional statement incase the year isnt available on the .csv file

min_life = float("inf")
max_life = float("-inf")
count = 0

min_country = ""
max_country = ""
min_year = 0
max_year = 0

with open("life-expectancy.csv") as file:
    next(file)

    for line in file:
        parts = line.strip().split(",")

        country = parts[0]
        year = int(parts[2])
        life = float(parts[3])

        if life < min_life:
            min_life = life
            min_country = country
            min_year = year

        if life > max_life:
            max_life = life
            max_country = country
            max_year = year

        count += 1

print(f"Processed {count} records.")
print(f"The overall max life expectancy is: {max_life:.2f} from {max_country} in {max_year}")
print(f"The overall min life expectancy is: {min_life:.2f} from {min_country} in {min_year}")

user_year = int(input("\nEnter the year of interest: "))

year_total = 0
year_count = 0

year_min = float("inf")
year_max = float("-inf")

year_min_country = ""
year_max_country = ""

with open("life-expectancy.csv") as file:
    next(file)

    for line in file:
        parts = line.strip().split(",")

        country = parts[0]
        year = int(parts[2])
        life = float(parts[3])

        if year == user_year:
            year_total += life
            year_count += 1

            if life < year_min:
                year_min = life
                year_min_country = country

            if life > year_max:
                year_max = life
                year_max_country = country

if year_count > 0:
    average = year_total / year_count

    print(f"\nFor the year {user_year}:")
    print(f"The average life expectancy across all countries was {average:.2f}")
    print(f"The max life expectancy was in {year_max_country} with {year_max:.2f}")
    print(f"The min life expectancy was in {year_min_country} with {year_min:.2f}")
else:
    print("No data found for that year.")