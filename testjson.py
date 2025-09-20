import json


def jsonTest(): 
    with open("stages.json") as json_file:
        json_data = json.load(json_file)
    print(json_data["stages"][0].get("stageID"))


jsonTest()