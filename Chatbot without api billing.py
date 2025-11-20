from openai import OpenAI
client = OpenAI(api_key="I do not have key")

#   Offline Chatbot 

def offline_chatbot(user_input):
    user_input = user_input.lower()
    if user_input in["quit","end","exit","bye"]:
        return "Bye have a nice day !"
    elif "hello" in user_input or "hii" in user_input or "hey" in user_input:
        return "Hey i am chatbot.h How can i help you?"
    elif "how are you" in user_input or "Are you fine" in user_input:
        return "Yes i am fine and you."
    elif "I am also fine" in user_input:
        return "Thats great!"
    elif "What is your name?" in user_input:
        return "My name is Chat_Bot, You can call me Bot."
    else:
        return "I am Not Understanding your languages. Sir you have not buy any api for AI generated text "
    
#   function to chat with OpenAI
def chat_online(user_input):
    try:
        response = client.chat.completions.create(
            model="",
            messages=[{"role":"user","content":user_input}]
        )
        return response.choices[0].message["content"]
    except Exception as e:
        return offline_chatbot(user_input)
    
    
# Save user_input and response in File
def save_conversation(user_input,response,filename="chat_history.txt"):
    with open(filename,"a" ,encoding="utf-8") as f:
        f.write(f"You :{user_input}\n")
        f.write(f"Chatbot :{response}\n")
    

if __name__=="__main__":
    print("Chatbot : Hello, For end you can type quit,end,bye and exit.")
    while True:
        user_input = input("You :")
        
        #Check if user want to quit.
        if user_input.lower() in ["quit","end","bye","exit"]:
            print("Chatbot :",offline_chatbot(user_input))
            break
        response = chat_online(user_input)
        print("Chatbot :",response)
        
        #Save conversation to file 
        save_conversation(user_input,response)