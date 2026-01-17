CRED_FILE = "credentials.txt"

def read_credentials():
    with open(CRED_FILE, "r") as f:
        username, password = f.read().strip().split(",")
    return username, password


# -------- WRITE CREDENTIALS --------
def write_credentials(username, password):
    with open(CRED_FILE, "w") as f:
        f.write(username + "," + password)
# ye function login panel k liye use huaa hai 
def login():
    
     attempts = 0
     saved_user, saved_pass = read_credentials()

     while attempts < 3:
        username = input("Enter username: ")
        password = input("Enter password: ")

        if username == saved_user and password == saved_pass:
            print("\nLogin Successful\n")
            return True
        else:
            attempts += 1
            print(f"Wrong credentials! Attempts left: {3 - attempts}\n")

     print("Too many wrong attempts. Access denied.")
     return False
 # ye vala function password change karne k liye use kiya gya hai 
def change_password():
    saved_user, saved_pass = read_credentials()

    current = input("Enter current password: ")
    if current != saved_pass:
        print("Current password is incorrect\n")
        return

    new_pass = input("Enter new password: ")
    confirm =input("Confirm new password: ")

    if new_pass == confirm and len(new_pass) >= 4:
        write_credentials(saved_user, new_pass)
        print("Password changed successfully\n")
    else:
        print("Password mismatch or too short\n")

def add_students():# yha par ak function start huye hai
        # yha file ko open kar ke read kiya gya hai "r" laga k
     name =input("enter your name: ")
     marks =int(input("enter your marks: "))
     if marks>50:
        result = "pass"
     else:
        result = "fail"#yha par simple condition check hui hai 
  # ye file handling ka code hai jha par ak student.txt name se ak file banai hai  
     with open("student.txt", "a") as f: 
           f.write(name + "," + str(marks) + "," + result + "\n")
           print("student record saved")
    
    
def view_students():# yha par ak function start huye hai
         with open("student.txt","r") as f:
          for line in f: #ye loop hai jaha par data ko type karne k liye
            name, marks, result =line.strip().split(",") #strip() ka use blankspace ko hatane k liye hai and split(",") ka use extra comma hatane k liye huaa hai
            print("Name:",name ,"| Marks:",marks, "|result:", result)
         
         
if login():        
     while True:
         # menu sho kiy gaya hai 
         print("1. Add Student")
         print("2. View Students")
         print("3. change password")
         print("4. Exit")
         choice =int(input("enter your choice: "))
         if choice ==1:
             add_students() # first function calling
              
         elif choice ==2:
             view_students()
             
         elif choice ==3:
             change_password()# second function calling
             
         elif choice ==4:
             break
         else:
             print("invalid choice")      