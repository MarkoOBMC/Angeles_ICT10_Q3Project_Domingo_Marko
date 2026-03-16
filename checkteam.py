from pyscript import document

def signup(e):
    regyes = document.getElementById("regyes").checked
    regno = document.getElementById("regno").checked

    if regyes:
        clearyes = document.getElementById("clearyes").checked
        clearno = document.getElementById("clearno").checked

        if clearyes:
            grade = int(document.getElementById("grade").value)
            section = document.getElementById("section").value

            if grade == 7:
                if section == "emerald":
                    document.getElementById("result").innerText = "Welcome to the Green Hornets!"
                    document.getElementById("teamimg").src = "hornets.jpg"

                elif section == "ruby":
                    document.getElementById("result").innerText = "Welcome to the Yellow Tigers!"
                    document.getElementById("teamimg").src = "tigers.jpg"

            elif grade == 8:
                if section == "emerald":
                    document.getElementById("result").innerText = "Welcome to the Red Bulldogs!"
                    document.getElementById("teamimg").src = "bulldogs.jpg"

                elif section == "ruby":
                    document.getElementById("result").innerText = "Welcome to the Blue Bears!"
                    document.getElementById("teamimg").src = "bears.jpg"

            elif grade == 9:
                if section == "emerald":
                    document.getElementById("result").innerText = "Welcome to the Red Bulldogs!"
                    document.getElementById("teamimg").src = "red_bulldogs.jpg"

                elif section == "ruby":
                    document.getElementById("result").innerText = "Welcome to the Blue Bears!"
                    document.getElementById("teamimg").src = "blue_bears.jpg"

            elif grade == 10:
                if section == "emerald":
                    document.getElementById("result").innerText = "Welcome to the Green Hornets!"
                    document.getElementById("teamimg").src = "green_hornets.jpg"

                elif section == "ruby":
                    document.getElementById("result").innerText = "Welcome to the Yellow Tigers!"
                    document.getElementById("teamimg").src = "yellow_tigers.jpg"

        else:
            document.getElementById("result").innerText = "Please secure medical clearance from the clinic first."
    else:
        document.getElementById("result").innerText = "Pleaser register first."