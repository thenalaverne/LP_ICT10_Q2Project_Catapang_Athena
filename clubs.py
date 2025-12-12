from pyscript import document, display


def showinfo(event):
club = document.getElementById("club").value


if club == "Robotics Club":
text = "Robotics Club\nBe techy. Tuesdays.\nMembers: 18"
elif club == "Dance Club":
text = "Dance Club\nFind your beat\nMembers: 25"
elif club == "Cooking Club":
text = "Cooking Club\nExplore basic cooking and make tasty food.\nMembers: 12"
else:
text = ""


display(text, target="info")