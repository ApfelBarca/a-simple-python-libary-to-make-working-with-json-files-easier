from Json_helper import Json_load

file = Json_load() # create an instance first and use it below this code

fallback = {
    "name": "Alex",
    "money": 100,
    "items": ["Apple", "Pineapple"]
}

load = file.load_file(file_name = "file.json", fallback_structure = fallback) # use the instance like this
# 1st Parametre: I use the file  name "file.json"
# 2nd Parametre: if the file is not created yet i use the 'fallback' variable and this is the fallback structure.
print(f"Current file: \n{load}")
# output: {'name': 'Alex', 'money': 100, 'items': ['Apple', 'Pineapple']}


# to avoid confusion:
# f strings are the same as print("Current file:", load) it's just a better version
# \n means new line example "Hi\nHow are you?"
# Output:

# Hi
# How are you?
load["name"] = "Apfel" # changes the name value from "Alex" to "Apfel"
load["money"] += 10
load["items"].append("Banana")

print(f"updated current file: \n{load}")

# output: {'name': 'Apfel', 'money': 110, 'items': ['Apple', 'Pineapple', 'Banana']}

# to make the value changes appear on the file use:

file.write_into_json_file(file_name = "file.json", structure = load, indentation = 5)
# 1st Parametre: Self-explanatory
# 2nd Parametre: the structure gets the returned value of the load variable 'load'
# 3rd Parametre: cleaner indentation so nothing gets squeezed together.
