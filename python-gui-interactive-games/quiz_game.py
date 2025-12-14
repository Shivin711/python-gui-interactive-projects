import tkinter as tk
import random
import time

quests = [
    "What is the derivative of x²?",
    "Who discovered gravity?",
    "What is the atomic number of oxygen?",
    "Which planet has the most moons?",
    "Who developed E=mc²?",
    "What is the powerhouse of the cell?",
    "What is 9*8?",
    "What gas do plants absorb?",
    "What is the speed of light (m/s)?",
    "Who wrote '1984'?",
    "What is 5³?",
    "Which element has the highest electronegativity?",
    "What is the longest river?",
    "What is the freezing point of water (°C)?",
    "Who painted the Mona Lisa?",
    "What does DNA stand for?",
    "What is the SI unit of force?",
    "Which gas is most abundant in air?",
    "Who discovered electrons?",
    "What is the capital of Japan?",
    "What is 7 factorial (7!)?",
    "What is the smallest prime number?",
    "Who wrote 'Hamlet'?",
    "What is the largest ocean?",
    "What is H₂O₂?",
    "What is the area of a circle formula?",
    "Who discovered penicillin?",
    "What type of bond shares electrons?",
    "What is the first element on the periodic table?",
    "What is the value of π to 3 decimal places?",
    "What is 2 to the fifth power?",
    "What is the hypotenuse in a right triangle?",
    "Who invented the telephone?",
    "What is the chemical symbol for potassium?",
    "Which law states F=ma?",
    "What is the sum of angles in a triangle?",
    "Who was the first U.S. president?",
    "What is the formula for speed?",
    "Which organ pumps blood?",
    "Which scientist proposed the uncertainty principle?",
]

opts = [
    ["x", "2x", "x²", "x³"],
    ["Newton", "Einstein", "Galileo", "Curie"],
    ["6", "8", "16", "32"],
    ["Earth", "Jupiter", "Mars", "Neptune"],
    ["Einstein", "Newton", "Bohr", "Heisenberg"],
    ["Mitochondria", "Nucleus", "Chloroplast", "Ribosome"],
    ["64", "72", "81", "96"],
    ["Oxygen", "Carbon dioxide", "Nitrogen", "Helium"],
    ["3×10^8", "3×10^6", "3×10^5", "3×10^7"],
    ["Orwell", "Huxley", "Hemingway", "Austen"],
    ["100", "125", "150", "175"],
    ["Oxygen", "Chlorine", "Fluorine", "Neon"],
    ["Amazon", "Nile", "Yangtze", "Mississippi"],
    ["0", "10", "100", "-10"],
    ["da Vinci", "van Gogh", "Picasso", "Michelangelo"],
    ["Deoxyribonucleic acid", "Ribonucleic acid", "Protein", "Lipid"],
    ["Newton", "Joule", "Watt", "Pascal"],
    ["Oxygen", "Nitrogen", "Carbon dioxide", "Argon"],
    ["Thomson", "Rutherford", "Bohr", "Curie"],
    ["Beijing", "Tokyo", "Seoul", "Bangkok"],
    ["49", "5040", "720", "40320"],
    ["1", "2", "3", "5"],
    ["Shakespeare", "Austen", "Dickens", "Homer"],
    ["Atlantic", "Indian", "Arctic", "Pacific"],
    ["Water", "Hydrogen peroxide", "Sulfuric acid", "Hydrochloric acid"],
    ["πr²", "2πr", "πd", "r²"],
    ["Pasteur", "Fleming", "Lavoisier", "Darwin"],
    ["Ionic", "Covalent", "Metallic", "Hydrogen"],
    ["Helium", "Hydrogen", "Oxygen", "Carbon"],
    ["3.14", "3.141", "3.142", "3.145"],
    ["16", "32", "64", "128"],
    ["Longest side", "Shortest side", "Opposite side", "Base"],
    ["Bell", "Edison", "Tesla", "Newton"],
    ["P", "K", "Pt", "Po"],
    ["Newton’s", "Einstein’s", "Kepler’s", "Ohm’s"],
    ["90°", "180°", "270°", "360°"],
    ["Lincoln", "Washington", "Jefferson", "Adams"],
    ["Distance × time", "Distance ÷ time", "Mass × acceleration", "Force × distance"],
    ["Liver", "Lungs", "Heart", "Kidney"],
    ["Einstein", "Heisenberg", "Bohr", "Schrödinger"],
]

correct = [
    "2x", "Newton", "8", "Jupiter", "Einstein", "Mitochondria", "72", "Carbon dioxide",
    "3×10^8", "Orwell", "125", "Fluorine", "Nile", "0", "da Vinci", "Deoxyribonucleic acid",
    "Newton", "Nitrogen", "Thomson", "Tokyo", "5040", "2", "Shakespeare", "Pacific",
    "Hydrogen peroxide", "πr²", "Fleming", "Covalent", "Hydrogen", "3.141",
    "32", "Longest side", "Bell", "K", "Newton’s", "180°", "Washington",
    "Distance ÷ time", "Heart", "Heisenberg"
]


root = tk.Tk()
root.title("Quiz Game")
root.geometry("145x50")
root.config(bg="tomato")
asked = 0

def main_quiz():
    
    global correct_ans, question, check1, check2, check3, check4, idx, quest, opt, asked
    correct_ans = ""
    
    asked += 1
    idx = random.randint(1, 25)
    quest = quests[idx]
    opt = opts[idx]
    random.shuffle(opt)
    
    for i in opt:
        if i == correct[idx]:
            correct_idx = i
            break
    
    for i in range(len(opt)):
        if correct_idx == opt[i]:
            correct_ans = i
            break

    print(correct_idx)
    print(correct_ans)
    root.geometry(f"{str(len(opt[0]) + len(opt[2]))*8}x75")
    #root.geometry(f"{max(len(quest), max(len(opt[0]), len(opt[1]), len(opt[2]), len(opt[3])))*10}x75")

    if asked == 1:
        question = tk.Label(root, text=quest, font=("Arial", 10, "normal"), bg="black", fg="white")
        question.grid(row=0, column=0, columnspan=2, sticky="w")
        
        check1 = tk.Button(root, text=f"A). {opt[0]}", bg="light blue", command=clicka)
        check1.grid(row=1, column=0, sticky="nsew")
        check2 = tk.Button(root, text=f"B). {opt[1]}", bg="light blue", command=clickb)
        check2.grid(row=1, column=1, sticky="nsew")
        check3 = tk.Button(root, text=f"C). {opt[2]}", bg="light blue", command=clickc)
        check3.grid(row=2, column=0, sticky="nsew")
        check4 = tk.Button(root, text=f"D). {opt[3]}", bg="light blue", command=clickd)
        check4.grid(row=2, column=1, sticky="nsew")
    else:
        question.config(text=quest)
        check1.config(text=f"A). {opt[0]}")
        check2.config(text=f"B). {opt[1]}")
        check3.config(text=f"C). {opt[2]}")
        check4.config(text=f"D). {opt[3]}")


def clicka():
    global question
    if correct_ans == 0:
        question.config(text="CORRECT", fg="green")
    else:
        question.config(text="INCORRECT", fg="light gray")
    main_quiz()


def clickb():
    global question
    if correct_ans == 1:
        question.config(text="CORRECT", fg="green")
    else:
        question.config(text="INCORRECT", fg="light gray")
    main_quiz()
    

def clickc():
    global question
    if correct_ans == 2:
        question.config(text="CORRECT", fg="green")
    else:
        question.config(text="INCORRECT", fg="light gray")
    main_quiz()


def clickd():
    global question
    if correct_ans == 3:
        question.config(text="CORRECT", fg="green")
    else:
        question.config(text="INCORRECT", fg="light gray")
    main_quiz()
    

def start_game():
    title.destroy()
    start.destroy()
    main_quiz()


title = tk.Label(root, text="WELCOME TO A QUIZ!", font=("Arial", 10, "bold"), bg="blue", fg="white")
title.grid(row=0, column=0)

start= tk.Button(root, text="Start", font=("Arial", 10, "normal"), bg="green", fg="white", command=start_game)
start.grid(row=1, column=0)

root.mainloop()