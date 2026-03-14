answers=[]
ansSet=["b","delhi","c","python","c","def","b","list","b",".py","c","for"]

marks=0

questions = [
    
    "1. What is the capital of India?\nA. Mumbai\nB. Delhi\nC. Kolkata\nD. Chennai",
    """
2. Which language does Django use?
A. Java
B. C++
C. Python
D. PHP""",
    """
3.Which symbol is used to define a function in Python?
A. func
B. define
C. def
D. function
    """,
    """
4.Which data type is used to store multiple items in order in Python?
A. Integer
B. List
C. Float
D. Boolean
    """,
    """
5.What is the correct file extension for Python files?
A. .java
B. .py
C. .html
D. .cpp
    """,
    """
6.Which keyword is used for a loop in Python?
A. repeat
B. loop
C. for
D. iterate
    """

]

for qus in questions:
    print(qus)
    a= input(("Enter your answers: "))
    a=a.lower()
    answers.append(a)

anslen=len(answers)
setlen=len(ansSet)

for i in range(anslen):
    if answers[i]==ansSet[2*i] or answers[i]==ansSet[2*i+1]:
        marks+=1
print(f"You scored: {marks}")
print(f"Percentage: {(marks/len(questions))*100:.2f}")