#open file using with so it closes after executing

with open('hr_system.txt') as hr_file:
    next(hr_file)
    for line in hr_file:
        parts = line.split()

        name = parts[0]
        id = int(parts[1])
        job_title = parts[2]
        salary = int(parts[3])
        paycheck_amount = salary

        if job_title.lower() == "engineer":
            paycheck_amount += 1000

        print(f"{name} (ID: {id}), {job_title} - ${paycheck_amount:.2f}")
        
