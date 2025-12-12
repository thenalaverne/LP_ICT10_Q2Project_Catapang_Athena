from pyscript import document, display


def calculate_gwa(event):
fname = document.getElementById("fname").value
lname = document.getElementById("lname").value


try:
sci = float(document.getElementById("science").value)
eng = float(document.getElementById("english").value)
ict = float(document.getElementById("ICT").value)
math = float(document.getElementById("math").value)
fil = float(document.getElementById("filipino").value)
pe = float(document.getElementById("PE").value)


gwa = (sci+eng+ict+math+fil+pe)/6


txt = (
f"Name: {fname} {lname}\n\n"
f"Science: {sci}\nEnglish: {eng}\nICT: {ict}\n"
f"Math: {math}\nFilipino: {fil}\nPE: {pe}\n\n"
f"GWA: {gwa:.2f}"
)


display(txt, target="output")


except:

display("Please enter this field.", target="output")
