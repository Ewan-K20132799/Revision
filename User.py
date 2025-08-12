

class User:

    def __int__(self,
                first_name,
                last_name):
        self.first_name = first_name
        self.last_name = last_name

    def describe_user(self,
                      os,
                      processor,
                      memory,
                      gpu
                      ):
        print(f"{self.first_name and self.last_name} is running {os} on {processor} with {memory} and a {gpu}.")

    def greet_user(self,
                   personal):
        print(f"{self.personal}")


user_1 = User()
user_2 = User()
user_3 = User()
user_4 = User()
user_5 = User()
user_6 = User()

user_1