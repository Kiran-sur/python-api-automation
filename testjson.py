from json import load, dump



with open('test1.json', 'r') as f:
    data = load(f)
   # print(data)

   # Define the new employee
new_employee = {
    "id": 103,
    "name": "Charlie Green",
    "role": "Tester",
    "skills": ["Selenium", "Python"],
    "projects": [
        {"name": "QA Automation", "status": "ongoing"}
    ]
}

new_location ={
    "locations": [
      {"city": "New York", "country": "USA"},
      {"city": "Berlin", "country": "Germany"}
    ]
  }

# Add the new employee to the list
data['company']['employees'].append(new_employee)
data1 = data
data['company'].append(new_location)

# Save the updated data back to a JSON file
with open('test1.json', 'w') as f:
    dump(data, f, indent=2)
    dump (data1,f, indent=1)
    print(data['company'])  # Debug print