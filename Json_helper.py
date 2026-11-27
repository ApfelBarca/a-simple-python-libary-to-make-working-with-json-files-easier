import json
class Json_load():
    """
    Made json simple and straight forwarding.
    """
    def load_file(self, file_name: str, fallback_structure):

        try:
            
            with open(file_name, "r", encoding = "utf-8") as load_file:
                return json.load(load_file)
            
        except (json.decoder.JSONDecodeError, FileNotFoundError):
            return fallback_structure 
        
            """
            this only gets used if it gets triggered by the exceptions above
            Return your structure ex: return {
            "Name": "Alex"
            }
            IMPORTANT: this only returns your strucutre and loads the file.
            It does not reload or update the file.

            this means returning the file is not enough you also need to write it
            by using the 'write_into_json_file' function

            more infos at the end of the code
            """

        except Exception as err:
            print(f"Unknown error: {err} occured.")
            return None

    def write_into_json_file(self, file_name: str, structure, indentation):
        try:

            with open(file_name, "w", encoding = "utf-8") as write_file:
                json.dump(structure, write_file, indent = indentation)

        except Exception as error:

            print(f"Error: {error} occured.")
            return None


"""
Now give the function: 'load_file' a variable
now you can access the json file:
for example if you only use a dictionary:

file = load_file()
file["name"] = "Messi"
this changes the name to Messi

Important: now you need to write it into the file by calling the function:
'write_into_json_file(parametre, parametre, parametre)'

Note: don't forget to write '.json' because it could end up as txt which is not
json functional.
encoding is used to support charachters across the world like arabic or
letters like 'ä', 'é', 'è' and etc.

"""

# ----


"""
A good example on how to use it clean:

my_wanted_structure_if_err_occurs = {

    "items": ["Apple", "Banana", "Pineapple"],

    "currency": "coins",

    "data": {
            "saved_coins": 100,
            "value_of_inventory": 314
    }

}

file1 = Json_load()
load = file1.load_file("file.json", my_wanted_structure_if_err_occurs)

Note: load is needed to recive the return of load_file()
it's also needed to access a json dictionary or list.

just like our previous example with Messi.


this is also used for the structure of the function:
'write_into_json_file'
let's add 50 coins to 'saved_coins'
load["data"]["saved_coins"] += 50

as you see we accessed data and in data we accessed the dictionary key:
'saved_coins' which right now has the value 100:
simple math: 100 + 50
150

--- IMPORTANT: the file still contains the value 100 in 'saved_coins' because we HAVE NOT changed it YET. to save it we NEED
--- to use the function 'write_into_json_file' to make it write the value into the file
--- it works like this:

--- write_into_json_file("file.json", load, 3) ---

- the first parametre is the file name that should get accessed.
- the second parametre gets thereturned load from the function 'load_file'.
- the third parametre gets the value of the indentation which is used to have a clean file:

from {"items":["..."],"data:{"saved_coins":100}"}

to 
    {
    "items": ["..."],
    data: {
        "saved_coins": 100
        }
    }
    
"""

# HAVE FUN.