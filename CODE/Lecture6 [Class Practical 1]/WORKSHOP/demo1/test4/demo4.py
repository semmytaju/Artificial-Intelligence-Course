# Import package
import aiml

# Load AIML file
chatbot = aiml.Kernel()
chatbot.learn("D:/DEMO/WORKSHOP/demo1/test4/test4.aiml")

# Loop/Pengulangan
while True:
    # Get respond
    answer = chatbot.respond(input(">> "));
    
    # Split and remove empty string
    lst_ans = list(answer.split(" "));
    lst_ans = list(filter(None, lst_ans));
    
    # Create Default answer
    if len(lst_ans) == 0:
        print("Silahkan dicoba lagi ya.");
    else:
        print(answer);
    