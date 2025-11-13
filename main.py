from pyscript import document

def general_weight_average(event=None):
    #all the values that we need to start the calculation process
    first_name = document.getElementById('firstname').value
    last_name = document.getElementById('lastname').value
    #float just in case you wanna be specific with your grade score
    Science = float(document.getElementById('Science_score').value)
    Math = float(document.getElementById('Math_score').value)
    English = float(document.getElementById('English_score').value)
    Filipino = float(document.getElementById('Filipino_score').value)
    ICT = float(document.getElementById('I.C.T_score').value)
    PE = float(document.getElementById('P.E_score').value)

    #puts the weight on each subject accordingly
    weighted_sum = (Science * 5 + Math * 5 + English * 5 + Filipino * 3 + ICT * 2 + PE * 1)
    total_units = (5 * 3) + 3 + 2 + 1
    gwa = weighted_sum / total_units

    #preset format for the output summary hohooho
    summary = f"""
    Science: {Science:.0f}
    Math: {Math:.0f}
    English: {English:.0f}
    Filipino: {Filipino:.0f}
    ICT: {ICT:.0f}
    PE: {PE:.0f}
    """
    #prompt: help me plsss 
    #Traceback (most recent call last): File "<exec>", line 58, 
    #in general_weight_average NameError: name 'display' is not defined
    #chatgpt response:
    #Got it — the NameError: name 'display' is not defined means that PyScript
    #can’t find the display function because in newer PyScript versions (like 2024.1.1), 
    #display() was removed and replaced by DOM manipulation via document.
    #Let’s fix your code ✅

    output_div = document.getElementById("output")
    output_div.innerHTML = f"""
    <p><strong>Name:</strong> {first_name} {last_name}</p>
    <pre>{summary}</pre>
    <p><strong>Your General Weighted Average is:</strong> {gwa:.2f}</p>
    """
