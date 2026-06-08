# Import package
import aiml

# Load AIML file
chatbot = aiml.Kernel()
chatbot.learn("D:/DEMO/WORKSHOP/demo1/test2/test2.aiml")

# Loop/Pengulangan
while True:
    answer = chatbot.respond(input(">> "))
    print(answer)