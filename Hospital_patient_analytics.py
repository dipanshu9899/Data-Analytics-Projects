print("--- Hospital Patient Analytics Report ---")
patient_records = [
    ["  rahul sharma  ", 45, "admitted", 88, "Delhi"],      
    ["priya rai", 12, "discharged", 98, "Mumbai"],
    ["  AMIT KUMAR  ", 65, "admitted", 94, "Delhi"],        
    ["sneha dubey", 28, "admitted", 82, "Bangalore"],      
    ["vikram singh", 72, "discharged", 96, "Mumbai"],
    ["  rohit verma  ", 19, "admitted", 97, "Delhi"]
]

count = 0
cleaned_names = []

for i in patient_records:
    # 1. Data Cleaning
    a = i[0].strip().title()
    cleaned_names.append(a)
    
    # 2. Condition 1: Critical Check 
    if i[2] == "admitted" and i[3] < 90:
        print(f"ALERT: {a} is Critical! Oxygen is {i[3]}%")
        
    # 3. Condition 2: Senior Citizen Check
    if i[1] >= 60:
        print(f"{a} (Senior Citizen) is currently {i[2]}")
        
    # 4. Condition 3: Delhi Counter
    if i[2] == "admitted" and i[4] == "Delhi":
         count += 1

print(f"\nTotal Admitted Patients from Delhi: {count}")
print(f"Cleaned Names List: {cleaned_names}")
