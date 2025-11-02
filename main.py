from tkinter import *
import requests

# get joke
def get_joke():
    try:
        url = "https://official-joke-api.appspot.com/random_joke"
        response = requests.get(url)
        data = response.json()
        setup = data['setup']
        punchline = data['punchline']
        text_label.config(text=f"{setup} \n\n {punchline}", fg="#333333")

    except Exception as e:
        text_label.config(text="Failed to load joke. Please try again later", fg="red")


# --------------- UI setup -----------------------#
screen = Tk()
screen.geometry("600x500")
screen.title("Random Joke App")
screen.config(bg="#eaf4fc")

head_label = Label(text="😁 Random Joke App 😁", font=("Arial",14,"bold"), bg="#eaf4fc", fg="#333333")
head_label.pack(pady=50)

text_label = Label(text="Click the button to get a joke!", font=("Arial",14), bg="white", fg="#555555")
text_label.pack(pady=40)

get_joke_button = Button(text="Get Joke", font=("Arial",12,"bold"), bg="#4CAF50", fg="white",activebackground="#45a049", activeforeground="white", command=get_joke)
get_joke_button.pack(pady=50)


screen.mainloop()