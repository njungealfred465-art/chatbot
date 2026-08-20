from nltk.chat.util import Chat,reflections
# sample pairs of inputs-output for the chatbot
pairs=[
    (r"hi|hello|hey",["Hi, How are you doing?","how may i help?","Hey 2 u gd ?"]),
(r"how are you?",["Am fine how my i assist","am good and u what do u want to discuss today ?"])
,
( r"(.*)color(.*)",["i specificaly i dont have any","we heve 7 colors in a rainbow","The flag has 4 colors in the flag "])
,
( r"(.*)(course|program)(.*)",["How long is it gong to take?","what are u opinions","Tell me about it"]),
(r"(.*)android(.*)",["Tell me about u Android","Which model is it","How long has it been doing that?"]),
(r"(.*)full stack(.*)",["How experienced is he ?","Either front or a backend developer"]),
(r"(.*)mobile\s?apps(.*)|(.*)applications(.*)" ,["yes i do teach ","Am one year experienced","I can assit u creact one"]),
(r"(.*)size(.*)",["this is medium","its small","its large","its extra large"]),
(r"(.*)price(.*)",["average price ","much cheaper","much expensive"]),
(r"(.*)",["i never understood"])
]

# creat a chatbot using the pairs 
chatbot=Chat(pairs,reflections)
# start a conversation with the chatbot 
print("Hi am u chatbot.Type 'quit'to end conversation.")
# keep the conversation to keep running forever 
#  NB  stop when user type quit
while True : 
    # store what user types in a variable 
    userinput=input("You: ")
    if userinput.lower()=='quit' :
        print("You have terminated the conversation.Have a gd day.")
        break 
    else:
        # take what the user types and look through the pairs to find a match 
        response =chatbot.respond(userinput)
        print("chatbot:",response)