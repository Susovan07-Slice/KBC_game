########           _______________RULES OF KBC_______________            ########


import numpy as np
import random



s=""" These are the following rules of KBC:


1. you will be asked 10 questions 

 _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _


2. each question wil have 4 options and there will be one correct answer

_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

3. you have to answer a question to see the next question and no question is skipped

_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

4. each question has a specific amount of money

_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

5. if you answer a question correctly, you will get the money

_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

6. question 1 and 2  has a money reward of ₹ 1000 and ₹ 2000 respectively

_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

7. from question 3 to 6 will have a 1'st level where for answering question 3 correctly
   you will get ₹ 3000 and that will be its base reward and then from question 4 to 6 
   you will get ₹ 4000, ₹ 5000, ₹ 6000 respectively but if you anwer any question wrong from 4 to 6 
   you will get ₹ 3000 as your reward

_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

8. from question 7 to 10 will have a 2nd level where for answering question 7 correctly
   you will get ₹ 18000 and that will be its base reward and then from question 8 to 10 
   you will get ₹ 24000, ₹ 30000, ₹ 36000 respectively but if you anwer any question wrong from 8 to 10 
   you will get ₹ 18000 as your reward
  
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

9. you have to answer all the questions to get the maximum reward

_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

10. whenever you answer a question you have to write the option (a/b/c/d) case independent

_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

11. you can quit the game any time in between the level1 and level2 but not in preliminary stage(Q1,Q2)
    you will all the money you have earned till that point   
   
   _______________________________________****_____________________________________"""

print()

name=input("    enter your name: ")
print()
gender=input("    enter your gender (M/F/O): ")
print()
print()
print()
print()
if gender.upper() == "M":
    print("     Hello Mr.", name)
    print()
    print(f"     Welcome Mr.{name} to KBC show of Sony TV , Hosted by me , I am the one and only Amitabh Bachchan ")
elif gender.upper() == "F":
    print("     Hello Ms.", name)
    print()
    print(f"     Welcome Ms.{name} to KBC show of Sony TV , Hosted by me , I am the one and only Amitabh Bachchan ")
elif gender.upper() == "O":
    print("     Hello Other.", name)
    print()
    print(f"     Welcome Other.{name} to KBC show of Sony TV , Hosted by me , I am the one and only Amitabh Bachchan  ")
else:
    print("     Invalid gender")

a="Computerji"
print("\n")
print("_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _")
print()
print(f" {name} please take your seat, you are very lucky to  sit on hot seat  ")
print()
print(f"    Here we present you my pal {a}     ")
print()
print(f"    {a} show the screen to our esteemed guest {name} ")
print("\n")
print(s)
print("\n")

#l=["Q1","Q2","Q3","Q4","Q5","Q6","Q7","Q8","Q9","Q10"]

print("Have you read all the rules? (yes/no)")
print()
response =input("enter Yes or No: ")
b=True
while b==True:
    if response.lower() == "yes":
        print("Great !!! let the show begins")
        print()
        print("Computerji question screen pe dikhaye")
        print()
        break
    else:
        print("Please read the rules carefully before starting the game")
        print()
        print("Computerji question screen pe dikhaye")
        print()
        print(s)
        response =input("enter Yes or No: ")
 
 #### QUESTIONS ARE SET IN DICTIONARY ####
l=["Q1","Q2","Q3","Q4","Q5","Q6","Q7","Q8","Q9","Q10"]

d_questions={
"Q1":'1. Which of these animals is known as the "Ship of the Desert"?',
"Q2":'2. What is the chemical symbol for table salt?',
"Q3":"3. Which planet is known as the Red Planet?",
"Q4":'4. The largest organ of the human body is?',
"Q5":'5. Which festival is known as the "Festival of Lights"?',
"Q6":'6.  Who is known as the "Missile Man of India"?',
"Q7":'7. Which of these  is the son of Indra (God of War) and means lightning?',
"Q8":"8. What does the 'F' stand for in the Motorsports popularly known as F1?",
"Q9":'9. In which city are the WHO (World Health Organization) headquarters located?',
"Q10":'10. What is the capital of Australia?'
}

#### CORRECT OPTIONS ARE SET IN DICTIONARY ####

d_correct_options={
"Q1":"(A)",
"Q2":"(B)",
"Q3":"(B)",
"Q4":"(B)",
"Q5":"(B)",
"Q6":"(A)",
"Q7":"(A)",
"Q8":"(C)",
"Q9":"(D)",
"Q10":"(D)"
}

Options=[
np.array([["(A) Camel","(B) Dog"],["(C) Horse","(D) Elephant"]]),
np.array([["(A) H2O","(B) NaCl"],["(C) CO2","(D) O2"]]),
np.array([["(A) Venus","(B) Mars"],["(C) Jupiter","(D) Saturn"]]),
np.array([["(A) Liver","(B) Skin"],["(C) Brain","(D) Heart"]]),
np.array([["(A) Holi","(B) Diwali"],["(C) Christmas","(D) Easter"]]),
np.array([["(A) Dr. A.P.J. Abdul Kalam","(B) Dr. C.V. Raman"],["(C) Dr. S. Radhakrishnan","(D) Dr. M.S. Swaminathan"]]),
np.array([["(A) Arjun","(B) Kartikeya"],["(C) Vayu","(D) Varun"]]),
np.array([["(A) Formula 1","(B) Fast"],["(C) Formula","(D) Formula 2"]]),
np.array([["(A) New York","(B) Paris"],["(C) London","(D) Geneva"]]),
np.array([["(A) Sydney","(B) Melbourne"],["(C) Adelaide","(D) Canberra"]])
]

print()
money_reward=0
def display_questions(d_questions,i,Options):
    question_key = l[i]
    print(d_questions[question_key])
    print()
    print(Options[i])
    print()
    
    print()
def display_life_line():
    print("Available life lines:")
    print("1. 50-50")
    print("2. Phone a Friend")
    print("3. Ask the Audience")
def display_questiononly(d_questions, i):
    question_key = l[i]
    print(d_questions[question_key])
def losing_message(money_reward):
    #print("OOPS!,you have given a wrong answer")
    if money_reward == 0:
        print("you have won nothing as this  is the preelimum question")
    else:
        print("Better luck next time!")
        print("Well played!!!...")
        print(f"Great!!!...,You have won Rs. {money_reward}")
        print("ye Dhan rashi apke khate mei jaate hue....")
    print(f"we are very pleased to have you as our participant")
    print("Deviyon aur Sajanavo, aapka logo ka bahut - bahut dhanyavaad!")
    print("Milte hai kisi aur din kisi naye episode ke saath!!.... aur kisi naye bhai ya bhen ke saath!!...  ")
    print("tab tak ke liye alvida!!!!, JAI JAGGANATH,Khush rahe..... swasthya rahe.....,BYE BYE...")
def winning_message(money_reward):
    print("Congratulations! You have won the game!")
    print("Well played!!!...")
    print("kya khela hai apne maja agaya bhaishahab , app is munch ke champion ke kitab mein naam likha chuke hai....")
    print(f"You have won Rs. {money_reward}")
    print("ye Dhan rashi apke khate mei jaate hue....")
    print(f"we are very pleased to have you as our participant")
    print("Deviyon aur Sajanavo, aapka logo ka bahut - bahut dhanyavaad!")
    print("Milte hai kisi aur din kisi naye episode ke saath!!.... aur kisi naye bhai ya bhen ke saath!!...  ")
    print("tab tak ke liye alvida!!!!, JAI JAGGANATH,Khush rahe..... swasthya rahe.....,BYE BYE...")
q="Q"

def get_answer(i):
    display_questions(d_questions, i, Options)
    available = [name for name, avail in life_line.items() if avail]
    if available:
        choice = input("Do you want to use a life line? (y/n): ")
        if choice.lower() == 'y':
            print("Available life lines:")
            for ll in available:
                print(f"  - {ll}")
            s = input("Enter life line -----> ")
            if s == "50-50" and life_line["50-50"]:
                life_line["50-50"] = False
                print("50-50 life line is used!")
                correct_opt = d_correct_options[l[i]]
                all_opts = ["(A)", "(B)", "(C)", "(D)"]
                wrong = [opt for opt in all_opts if opt != correct_opt]
                random.shuffle(wrong)
                remove = wrong[:2]
                print("Remaining options:")
                opt_list = [Options[i][0][0], Options[i][0][1], Options[i][1][0], Options[i][1][1]]
                for opt in opt_list:
                    label = opt.split()[0]
                    if label not in remove:
                        print(f"  {opt}")
                print()
            elif s == "audience poll" and life_line["audience poll"]:
                life_line["audience poll"] = False
                print("Audience poll used!")
                print(f"Audience votes are highest for: {d_correct_options[l[i]]}")
            elif s == "phone a friend" and life_line["phone a friend"]:
                life_line["phone a friend"] = False
                print("Phone a friend used!")
                correct = d_correct_options[l[i]]
                if random.random() > 0.3:
                    print(f"Your friend suggests: {correct}")
                else:
                    wrong = ["(A)","(B)","(C)","(D)"]
                    wrong.remove(correct)
                    print(f"Your friend suggests: {random.choice(wrong)} (not sure though)")
            else:
                print("Invalid or already used lifeline!")
    your_answer = input("Enter your answer: ")
    Ans = your_answer.upper()
    return f'({Ans})'

life_line={"50-50":True,"audience poll":True,"phone a friend":True}



for i in range(len(l)):
    
    if i in [0,1]:
        ans = get_answer(i)
        if i==0 and ans == d_correct_options[l[i]]:
            print("Correct!,Kudos you have won ₹ 1000")
            money_reward += 1000
        elif i==1 and ans == d_correct_options[l[i]]:
            print("Correct!,Bravo you have won ₹ 2000")
            money_reward += 2000
        else:
            print("OOPS!,you have given a wrong answer")
            losing_message(money_reward)
            break
    
    elif i in [2,3,4,5]:
        
        q=input("press any key to continue: /or press 'q' to quit: ")
        if q.lower() == 'q':
            print("you have quit the game")
            losing_message(money_reward)
            break
        
        if i==2:
            print("congrats you have successfully crossed the preelimum round and you have won ₹ 3000")
            print("now you are in the first level of the game")
            print("now you have to answer 4 questions and if you answer all 4 questions correctly you will get ₹ 6000")
            print("but if you answer any question wrong you will get ₹ 3000")
            print("so be careful while answering the questions")
            print("let's start the first level of the game")
            print()
            print("if u answer Q3 correctly you will get ₹ 3000 and this is your base amount ")
            print("if u answer Q4 correctly you will get ₹ 4000")
            print("if u answer Q5 correctly you will get ₹ 5000")
            print("if u answer Q6 correctly you will get ₹ 6000")
            print("if u answer any question from 4 to 6 wrong ,you will get ₹ 3000 the base amount")
            print("Q3:")
            ans = get_answer(i)
            if ans == d_correct_options[l[i]]:
                print("Correct!,Bravo you have won ₹3000")
                money_reward += 3000
            else:
                print("OOPS!,you have given a wrong answer")
                losing_message(money_reward)
                break
            
        if i==3:
            print("Q4:")
            ans = get_answer(i)
            if ans == d_correct_options[l[i]]:
                print("Correct!,Bravo you have won ₹4000")
                money_reward += 4000
            else:
                print("OOPS!,you have given a wrong answer")
                losing_message(money_reward)
                break
            
        if i==4:
            print("Q5:")
            ans = get_answer(i)
            if ans == d_correct_options[l[i]]:
                print("Correct!,Bravo you have won ₹5000")
                money_reward += 5000
            else:
                print("OOPS!,you have given a wrong answer")
                losing_message(money_reward)
                break
            
        elif i==5:
            print("Q6:")
            ans = get_answer(i)
            if ans == d_correct_options[l[i]]:
                print("Correct!,Bravo you have won ₹6000")
                money_reward += 6000
            else:
                print("OOPS!,you have given a wrong answer")
                losing_message(money_reward)
                break
            
    elif i in [6,7,8,9]:
        
        q=input("press any key to continue: /or press 'q' to quit: ")
        if q.lower() == 'q':
            print("you have quit the game")
            losing_message(money_reward)
            break
        
        if i == 6:
            print("congrats you have successfully crossed the first level and you have won ₹ 18000")
            print("now you are in the second level of the game")
            print("now you have to answer 4 questions and if you answer all 4 questions correctly you will get ₹ 30000")
            print("but if you answer any question wrong you will get ₹ 18000")
            print("so be careful while answering the questions")
            print("let's start the second level of the game")
            print()
            print("if u answer Q7 correctly you will get ₹ 18000 and this is your base amount ")
            print("if u answer Q8 correctly you will get ₹ 24000")
            print("if u answer Q9 correctly you will get ₹ 30000")
            print("if u answer Q10 correctly you will get ₹ 36000")
            print("if u answer any question from 7 to 10 wrong ,you will get ₹ 18000 the base amount")
            print("Q7:")
            ans = get_answer(i)
            if ans == d_correct_options[l[i]]:
                print("Correct!,Bravo you have won ₹18000")
                money_reward += 18000
            else:
                print("OOPS!,you have given a wrong answer")
                losing_message(money_reward)
                break
        if i == 7:
            print("Q8:")
            ans = get_answer(i)
            if ans == d_correct_options[l[i]]:
                print("Correct!,Bravo you have won ₹24000")
                money_reward += 24000
            else:
                print("OOPS!,you have given a wrong answer")
                losing_message(money_reward)
                break
        if i == 8:
            print("Q9:")
            ans = get_answer(i)
            if ans == d_correct_options[l[i]]:
                print("Correct!,Bravo you have won ₹30000")
                money_reward += 30000
            else:
                print("OOPS!,you have given a wrong answer")
                losing_message(money_reward)
                break
        if i == 9:
            print("Q10:")
            ans = get_answer(i)
            if ans == d_correct_options[l[i]]:
                
                money_reward += 36000
                print("Sat....... crore..........")
                winning_message(money_reward)
                break
            else:
                print("OOPS!,you have given a wrong answer")
                losing_message(money_reward)
                break

####         ________________________________***************__________________________________        #####




