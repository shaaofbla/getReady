import json

import re

def ends_with_letter_number(s):
    return bool(re.search(r'[A-Za-z]\d$', s))

def ends_with_dot_number(s):
    return bool(re.search(r'\.\d$', s))

with open('data/mathElementsUp.json', 'r') as file:
    elements = json.load(file)
file.close()

j = 0
for i,element in enumerate(elements):
    if element["type"] == "edge":
        print(element["data"]["target"])
        #print(len(element["data"]["id"]))
        if ends_with_letter_number(element["data"]["target"]):
            #print(element["data"]["target"][-2:])
            j+=1
            elements[i]["data"]["targetLevel"] = element["data"]["target"][-2:]
            elements[i]["data"]["edgeLevel"] = 3
        elif ends_with_dot_number(element["data"]["target"]):
            elements[i]["data"]["edgeLevel"] = 2
        else:
            elements[i]["data"]["edgeLevel"] = 1


print(elements)

with open('data/mathElements.json', 'w') as file:
    json.dump(elements, file, indent=4)
file.close()