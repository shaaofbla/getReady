import json
import pandas as pd
import plotly.express as px
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


file_path = os.path.join(BASE_DIR,'data', 'germanElements.json')
with open(file_path, 'r') as file:
    elements = json.load(file) 
file.close()

file_path = os.path.join(BASE_DIR,'data', 'jobIdstoJobNames.json')
with open(file_path, 'r') as file:
    profilesLabels = json.load(file)
file.close()

germanTargets = {}

for element in elements:
    id = element['data']['id']
    if "profile" in element['data']:
        for target in element['data']['profile']:
            if target not in germanTargets:
                germanTargets[target] = [id]
            else:
                germanTargets[target].append(id)

data = {
    "jobId": [], 
    "nTargetsGerman": [], 
    "nTargetsMath": [], 
    "jobName": [], 
    "Level": [], 
    "nTargetsGerman_Sprechen": [], 
    "nTargetsGerman_Schreiben": [], 
    "nTargetsGerman_Hören": [], 
    "nTargetsGerman_Lesen": [],
    "nTargetsMath_ZuV": [],
    "nTargetsMath_FuR": [],
    "nTargetsMath_GFDuZ": []
}

for jobId in germanTargets:
    print(jobId)
    print(len(germanTargets[jobId]))
    data["jobId"].append(jobId)
    data["nTargetsGerman"].append(len(germanTargets[jobId]))
    data["jobName"].append(profilesLabels[jobId])
    if "EBA" in profilesLabels[jobId]:
        data["Level"].append("EBA")
    elif "EFZ" in profilesLabels[jobId]:
        data["Level"].append("EFZ")
    elif "BM" in profilesLabels[jobId]:
        data["Level"].append("BM")
    else:
        data["Level"].append("Other")
        print(data["jobName"])

    Sprechen = 0
    Schreiben = 0
    Hören = 0
    Lesen = 0

    for target in germanTargets[jobId]:
        print(target[2])

        if target[2] == "3":
            Sprechen = Sprechen + 1
        elif target[2] == "4":
            Schreiben = Schreiben + 1
        elif target[2] == "1":
            Hören = Hören + 1
        elif target[2] == "2":
            Lesen = Lesen + 1
    
    data["nTargetsGerman_Sprechen"].append(Sprechen)
    data["nTargetsGerman_Schreiben"].append(Schreiben)
    data["nTargetsGerman_Hören"].append(Hören)  
    data["nTargetsGerman_Lesen"].append(Lesen)  
        
print(data) 



#print(data)
    
mathTargets = {}

with open('mathElements.json', 'r') as file:
    elements = json.load(file)  
file.close()

for element in elements:
    id = element['data']['id']
    if "profile" in element['data']:
        for target in element['data']['profile']:
            if target not in mathTargets:
                mathTargets[target] = [id]
            else:
                mathTargets[target].append(id)

data["nTargetsMath"] = [0]*len(data["jobId"])
data["nTargetsMath_ZuV"] = [0]*len(data["jobId"])
data["nTargetsMath_FuR"] = [0]*len(data["jobId"])
data["nTargetsMath_GFDuZ"] = [0]*len(data["jobId"])
data["nTargetsGerman_Hören_relativ"] = [0]*len(data["jobId"])
data["nTargetsGerman_Sprechen_relativ"] = [0]*len(data["jobId"])
data["nTargetsGerman_Schreiben_relativ"] = [0]*len(data["jobId"])
data["nTargetsGerman_Lesen_relativ"] = [0]*len(data["jobId"])
data["nTargetsMath_ZuV_relativ"] = [0]*len(data["jobId"])
data["nTargetsMath_FuR_relativ"] = [0]*len(data["jobId"])
data["nTargetsMath_GFDuZ_relativ"] = [0]*len(data["jobId"])

for jobId in mathTargets:
    print(jobId)
    print(len(mathTargets[jobId]))
    if jobId in data["jobId"]:
        index = data["jobId"].index(jobId)
        data["nTargetsMath"][index] = len(mathTargets[jobId])
        
        # Count each math field
        ZuV = 0  # Zahlen und Variablen
        FuR = 0  # Form und Raum
        GFDuZ = 0  # Grössen, Funktionen, Daten und Zufall
        
        for target in mathTargets[jobId]:
            # Math element IDs: e.g., "JBCoif-ZuV-1" or "JBCoif-FuR-2"
            print(target)
            if target.startswith("ZuV"):
                ZuV += 1
            elif target.startswith("FuR"):
                FuR += 1
            elif target.startswith("GFDuZ"):
                GFDuZ += 1
        
        data["nTargetsMath_ZuV"][index] = ZuV
        data["nTargetsMath_FuR"][index] = FuR
        data["nTargetsMath_GFDuZ"][index] = GFDuZ

for i in range(len(data["jobId"])):
    ## Normalize German target counts
    data["nTargetsGerman_Hören_relativ"][i] = data["nTargetsGerman_Hören"][i]/max(data["nTargetsGerman_Hören"])
    data["nTargetsGerman_Sprechen_relativ"][i] = data["nTargetsGerman_Sprechen"][i]/max(data["nTargetsGerman_Sprechen"])
    data["nTargetsGerman_Schreiben_relativ"][i] = data["nTargetsGerman_Schreiben"][i]/max(data["nTargetsGerman_Schreiben"])
    data["nTargetsGerman_Lesen_relativ"][i] = data["nTargetsGerman_Lesen"][i]/max(data["nTargetsGerman_Lesen"])
    ## Normalize Math target counts
    data["nTargetsMath_ZuV_relativ"][i] = data["nTargetsMath_ZuV"][i]/max(data["nTargetsMath_ZuV"])
    data["nTargetsMath_FuR_relativ"][i] = data["nTargetsMath_FuR"][i]/max(data["nTargetsMath_FuR"])
    data["nTargetsMath_GFDuZ_relativ"][i] = data["nTargetsMath_GFDuZ"][i]/max(data["nTargetsMath_GFDuZ"])


print(data)

with open("statData.json", "w") as outfile:
    json.dump(data, outfile, indent=4)
outfile.close()

df = pd.DataFrame(data)
#print(df.shape)
#fig = px.line_polar(df.loc("JBCoif030"), r=["nTargetsGerman_Sprechen", "nTargetsGerman_Schreiben", "nTargetsGerman_Hören", "nTargetsGerman_Lesen"], theta=["Sprechen", "Schreiben", "Hören", "Lesen"], line_close=True)
#fig.show()            

#quit()

#fig = px.scatter(df, x="nTargetsGerman", y="nTargetsMath", hover_data=["jobName"], color="Level")
#fig.show()