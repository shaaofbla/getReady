import json
import dicttoxml


with open("stylesheet.json", "r") as file:
    stylesheet = json.load(file)    
file.close()

xml = dicttoxml.dicttoxml(stylesheet, attr_type=False)

with open("stylesheet.xml", "wb") as file:
    file.write(xml) 
file.close()