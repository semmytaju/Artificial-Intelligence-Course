# Import package
import aiml

# Load AIML file
chatbot = aiml.Kernel()
chatbot.learn("D:/DEMO/WORKSHOP/demo1/test3/test3.aiml")

# Loop/Pengulangan
while True:
    answer = chatbot.respond(input(">> "))
    print(answer)