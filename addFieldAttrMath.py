import json

file_path = "./data/mathElements.json"
out_path = "./data/mathElements_withField.json"

with open(file_path, 'r') as file:
    elements = json.load(file)
file.close()



for i, element in enumerate(elements):
    #if element['type'] == 'node':
    id = element['data']['id']
    if id.startswith("ZuV"):
        element['data']['field'] = "ZuV"
    elif id.startswith("FuR"):
        element['data']['field'] = "FuR"
    elif id.startswith("GFDuZ"):
        element['data']['field'] = "GFDuZ"
    else:
        print("No field found for element")
    print(element['data'])
    elements[i] = element

with open(out_path, 'w') as file:
    json.dump(elements, file, indent=4)
file.close()

