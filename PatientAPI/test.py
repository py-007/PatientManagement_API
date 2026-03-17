# l1 = [10,20,14]
# new = sorted(l1,reverse=True)
# print(new)

# l1 = ['Kitesss in the sky','Hello guys','Python']
# new = sorted(l1,key=len,reverse=True)
# print(new)

p1 = {
  "P001": {
    "name": "Rahul Sharma",
    "age": 32,
    "address": "Delhi",
    "height": 170,
    "weight": 72,
    "bmi": 24.9,
    "verdict": "Normal"
  },
  "P002": {
    "name": "Anita Verma",
    "age": 28,
    "address": "Mumbai",
    "height": 160,
    "weight": 85,
    "bmi": 33.2,
    "verdict": "Obese"
  },
  "P003": {
    "name": "Rohan Gupta",
    "age": 45,
    "address": "Bangalore",
    "height": 175,
    "weight": 68,
    "bmi": 22.2,
    "verdict": "Normal"
  },
  "P004": {
    "name": "Priya Singh",
    "age": 35,
    "address": "Lucknow",
    "height": 158,
    "weight": 50,
    "bmi": 20.0,
    "verdict": "Healthy"
  },
  "P005": {
    "name": "Amit Kumar",
    "age": 40,
    "address": "Jaipur",
    "height": 168,
    "weight": 95,
    "bmi": 33.7,
    "verdict": "Obese"
  }
}

print(p1.values())

print("="*50)

sorted_data = sorted(p1.values(),key = lambda x:x.get('height',0),reverse = True)
print(sorted_data)