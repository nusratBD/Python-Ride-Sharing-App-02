import hashlib
from Brta import BRTA
authority=BRTA()
class User:
    def __init__(self,name,email,phone,password):
        self.name=name
        self.email=email
        self.phone=phone
        pwd_encrypted=hashlib.md5(password.encode()).hexdigest()
        with open("users.txt","a") as f:
            f.write(f'{email} {pwd_encrypted}\n')
            print(f"{name} Created")
        f.close()
    @staticmethod
    def log_in(email,password):
        with open("users.txt","r") as f:
            lines=f.readlines()
            for line in lines:
                if email in line:
                    stored_pwd=line.split(" ")[1].strip()
        f.close()
        hashed_pwd=hashlib.md5(password.encode()).hexdigest()
        if hashed_pwd==stored_pwd:
            print("Valid User")
        else:
            print("Invalid User")

class Rider(User):
    def __init__(self,name,email,phone,password,location,balance):
        super().__init__(name,email,phone,password)
        self.license=license
        self.balance=balance   
    def set_location(self,location):
        self.location=location
    def get_location(self):
        return self.location  
    def request_trip(self,destination):
        pass
    def start_trip(self,fare):
        balance-=fare  
class Driver(User):
    def __init__(self,name,email,phone,password,location,license):
        super().__init__(name,email,phone,password)
        self.location=location
        self.license=license
        self.driver_validity=authority.validate_license(email,license)
        self.earning=0
    def driving_test(self):
        result=authority.driving_test(self.email)
        if result==False:
            print("Sorry you failed. Try again")
        else:
            self.license=result
            self.driver_validity=True
    def start_trip(self,destination,fare):
        self.earning+=fare
        self.location=destination


d1=Driver("kuber","kuber@gmail.com","97643322","kopila","45","5678")
result=authority.validate_license(d1.email,d1.license)  
print(result)   
d1.driving_test()
result=authority.validate_license(d1.email,d1.license)  
print(result)
# u1=User("Nusrat","nusrat1@gmail.com","09653542","something")
# User.log_in("nusrat1@gmail.com","something")
