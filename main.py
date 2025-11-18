from pyscript import display, document

def genWeightedAverage(e):
    # Get initial variables
    science = float(document.getElementById("science").value)
    math = float(document.getElementById("math").value)
    english = float(document.getElementById("english").value)
    filipino = float(document.getElementById("filipino").value)
    ict = float(document.getElementById("ict").value)
    pe = float(document.getElementById("pe").value)
    firstName = document.getElementById("first-name").value
    lastName = document.getElementById("last-name").value
    units_subject = (5, 3, 2, 1)
    subjects = ["Science", "Math", "English", "Filipino", "ICT", "PE"]

    # Calculating Weights & GWA
    weighted_sum = (science * 5 + math * 5 + english * 5 + filipino * 3 + ict * 2 + pe * 1)
    total_units = (5 * 3) + 3 + 2 + 1
    gwa = weighted_sum / total_units

    # Summary Text
    summary = f""" {subjects[0]}: {science:.0f}
    {subjects[1]}: {math:.0f}
    {subjects[2]}: {english:.0f}
    {subjects[3]}: {filipino:.0f}
    {subjects[4]}: {ict:.0f}
    {subjects[5]}: {pe:.0f}
    """

    # Display
    display(f'Name: {firstName} {lastName}', target="student-info")
    display(summary, target='summary')
    display(f'Your general weighted average is {gwa:.2f}', target='output')

