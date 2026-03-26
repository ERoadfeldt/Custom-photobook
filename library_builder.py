"""
Custom library building program for photobook project
========================
By: Ethan Roadfeldt
Date: 3/25/2026
Description:
A simple JSON dictonary builder intended for use with my custom photobook project. scans the "pictures" directory and walks down all contained folders to generate the dictonary.
Uses the names of all found folders to generate a list of available "events" users of the photobook program can select for viewing.
"""

import os
import json
reference_object = {"img_location":"", "special_note":"","event":"","display_text":0} #not used, only intended as an example of a dictonary entry's structure and as backup incase the structure is somehow corrupted
output_dictionary = {}
event_list = set()
event_list.add("all")
num_files = 0
base_directory = "pictures/"
for root, dirs, files in os.walk(base_directory):
    print(files)
    print(dirs)
    print(root)
    if len(files) != 0:
        for img in files:
            new_entry = {"img_location":"", "special_note":"","event":"","display_text":0}
            new_entry["img_location"] = root +"/" + img
            new_entry["event"] = root.split("/")[1]
            event_list.add(new_entry["event"])
            num_files +=1
            output_dictionary.update({"photo"+str(num_files): new_entry})
    else:
            print("err, no photos or photo folders were found. please supply at least one image in a named folder to create library")
    print("--------")

print(output_dictionary)
with open('new_photo_library.JSON', 'w') as json_file:
    json.dump(output_dictionary, json_file, indent=4)

with open('externally_changable_setting_options.JSON', 'r') as json_file:
    print(json_file)
    current_settings = json.load(json_file)
    current_settings["event_list"] = list(event_list)
    print(current_settings)
with open('externally_changable_setting_options.JSON', 'w') as json_file:
    json.dump(current_settings, json_file, indent=4)