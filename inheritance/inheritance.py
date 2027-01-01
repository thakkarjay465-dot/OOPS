class Agent: 
    def __init__(self, name):
        self.name = name 

    def start(self):   
        return f"{self.name} Started"

class Emailagent(Agent):
    def start(self):
        message = super().start()
        return f"{message}\nchecking emails"

class FileAgent(Agent):
    def start(self):
        message = super().start()
        return f"{message}\nreading file"

bot = Agent("Email")
print(bot.start())

mail = Emailagent("gmail")
print(mail.start())

file = FileAgent("Notes")
print(file.start())