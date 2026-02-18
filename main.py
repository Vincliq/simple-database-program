import json

def load_data():
    try:

        with open("mypasswords.json", "r") as data_file:
            data = json.load(data_file)
            return data
        
    except FileNotFoundError:
        print("No Data IS FOUND!")
        return {}
    
    except json.JSONDecodeError:
        print("File is corrupted, Starting Fresh")
        return {}
    
def save_password(password, website):
    data = load_data()

    data[website] =  password
    with open("mypasswords.json", "w") as data_file:
        
        json.dump(data, data_file, indent=4)

        print(f"Password for {website}")

def get_password(website):

        data = load_data()
        found_password = data.get(website.lower())
        
        if found_password:
            print(f"Pass is here! {website} : {found_password}")
        else:
            print(f"No pass was found for {website}")


while True:
    print(" --- PASSWORD SAVER ---")
    choice = input("type 'add' to save, 'get' to find, 'hello' to greet, or 'q' to quit: ").lower()

    if choice == "q":
       break

    elif choice == "hello":
        print("Hello, World!")

    elif choice == "add":
        site = input("Website: ")
        pw = input("password: ")
        save_password(site, pw)

    elif choice == "get":
        site = input("Website to find?")
        get_password(site)

    else:
        print("Invaild Choice")