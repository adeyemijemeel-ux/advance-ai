import colorama
from colorama import Fore, Style
from textblob import TextBlob

colorama.init()

conversation_history =[]

print(f"{Fore.CYAN} Welcome to Sentiment Spy! {Style.RESET_ALL}")

user_name = input(f"{Fore.MAGENTA} please enter your name : {Style.RESET_ALL}").strip()
if not user_name :
    user_name = "Mystery Agent"


print(f"\n{Fore.CYAN}Hello, Agent {user_name}!")
print(f"Type a sentence and i will analyze it's Sentiment using TextBlob.")
print(f"Type  {Fore.YELLOW} 'reset' {Fore.CYAN}, {Fore.Yellow}'history' {Fore.CYAN},"f"or {Fore.Yellow}'exit'{Fore.CYAN} to quit.{Style.RESET_ALL}\n")


#Main loop
while True:
    user_input = input(f"{Fore.GREEN}>> {Style.RESET_ALL}").strip()

    if not user_input :
        print(f"{Fore.Red}please enter some text or valid command. {Style.RESET_ALL}")
        continue
    #Exit command
    if user_input.lower()== "exit":
        print(f"\n{Fore.BLUE} Exitng Sentiment Spy. Farewell, Agent {user_name}! {Style.RESET_ALL}")
        break
    elif user_input.lower()=="reset":
        conversation_history.clear()
        print(f"{Fore.CYAN} All conversation history cleared! {Style.RESET_ALL}")
        continue

    elif user_input.lower() == "history":
        if not conversation_history:
            print(f"{Fore.YELLOW} No converstion history yet.{Style.RESET_ALL}")
        else:
            print(f"{Fore.CYAN} converstion History:{Style.RESET_ALL}")
            for idx, (text, polarity, sentiment_type) in enumerate(conversation_history, start =1):
                if sentiment_type == "Positive":
                    color, emoji = Fore.GREEN, "☺️"
                elif sentiment_type == "Negative":
                    color, emoji = Fore.RED, "😓"
                else: 
                    color, emoji = Fore.YELLOW,"🤨"
                print(f"{idx}.{color}{emoji} {text}"
                      f"(Polarity: {polarity:.2f}, {sentiment_type}){Style.RESET_ALL}")
            continue
    polarity = TextBlob(user_input).sentiment.polarity
    if polarity > 0.25:
        sentiment_type, color , emoji = "Positive", Fore.Green, "☺️"
    elif polarity < -0.25:
        sentiment_type, color , emoji = "Negative", Fore.Red, "☺️"
    else:
        sentiment_type, color , emoji = "Neutral", Fore.Yellow ," 😐"         
                   
    conversation_history.append(user_input, polarity, sentiment_type)
    print(f"{color}{emoji}{sentiment_type} sentiment detected!" 
          f"(Polarity: {polarity:.2f}){Style.RESET_ALL}")                    
    
                