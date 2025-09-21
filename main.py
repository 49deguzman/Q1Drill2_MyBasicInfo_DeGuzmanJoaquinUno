from pyscript import document, display

def generate(e):  #obtain the values from the input fields
    name = (document.getElementById("inp1").value)
    age = (document.getElementById("inp2").value)
    school = (document.getElementById("inp3").value)

    profile = f"""Student Profile:\rName:\t {name}\rAge:\t {age} years old\rSchool:\t {school}""" #formatted multiline string to display the profile
    document.getElementById("out1").innerText = profile #used document.getElementById to avoid stacking of outputs

    notes = f"""{name} is currently {age} years old and studies at {school}.\rThis information was gathered through input fields\rand displayed using Python code.""" #seperate string for notes
    document.getElementById("out2").innerText = notes
    