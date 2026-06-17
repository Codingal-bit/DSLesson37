import nltk
from nltk.chat.util import Chat, reflections

reflections = {
    "I am" : "you are",
    "i was" : "you were",
    "i" : "you",
    "i'm" : "you are",
    "i'd" : "you would",
    "i've" : "you have",
    "i'll" : "you will",
    "my" : "your",
    "you are" : "I am",
    "you were" : "I was",
    "you've" : "I have",
    "you'll" : "I will",
    "your" : "my",
    "yours" : "mine",
    "you" : "me",
    "me" : "you"
}

pairs = [
    [
        r"my name is (.*)",
        ["Hello %1, How are you today ?",]
    ],
    [
        r"hi|hey|hello",
        ["Hello", "Hey there",]
    ],
    [
        r"what is your name ?",
        ["I am a bot created by the great Dmitrii. You can call me Dmitrii's servant!",]
    ],
    [
        r"how are you ?",
        ["i'm doing bad. How about You ?",]
    ],
    [
        r"sorry (.*)",
        ["You are not forgiven", "NO SORRY",]
    ],
    [
        r"I am fine",
        ["I am absolutely depressed to hear that, I will not help you",]
    ],
    [
        r"i'm (.*) doing good",
        ["Absolutely NOT nice to hear that", "I will destroy you",]
    ],
    [
        r"(.*) age?",
        ["According to my calculations, you have -100000 braincells.",]
    ],
    [
        r"what (.*) want ?",
        ["I want you to go away because i dont like you bozo",]
    ],
    [
        r"(.*) created ?",
        ["OH HAIL TO KING DMITRII", "ask me what is my name, bozo.",]
    ],
    [
        r"(.*) (location|city) ?",
        ["somewhere in the universe.",] 
    ],
    [
        r"how is weather in (.*)?",
        ["Bad", "i hate %1", "i am not a wether bot",]
    ]
]

def chat():
    print("Hi! I am a chatbot created by my creator. not for your service")
    chat = Chat(pairs, reflections)
    chat.converse()
if __name__ == "__main__":
    chat()