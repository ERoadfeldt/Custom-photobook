"""
Custom music library building program for photobook project
========================
By: Ethan Roadfeldt
Date: 3/25/2026
Description:
A simple JSON dictonary builder intended for use with my custom photobook project. scans the "music" directory and walks down all contained files to generate the dictonary.
Uses the names of all found tracks to generate a list of available "events" users of the photobook program can select for viewing.
"""
import os
import json
reference_object = {"music_location":"", "music_title":""} #not used, only intended as an example of a dictonary entry's structure and as backup incase the structure is somehow corrupted
output_dictionary = {} 
track_list=[]
num_files = 0
base_directory = "music/"
for root, dirs, files in os.walk(base_directory):
    if len(files) != 0:
        for track in files:
            new_entry = {"music_location":"", "music_title":""}
            new_entry["music_location"] = base_directory + track
            new_entry["music_title"] = track.split(".")[0]
            track_list.append(new_entry["music_title"])
            num_files +=1
            output_dictionary.update({"track"+str(num_files): new_entry})
        else:
            print("err, no music tracks were found. please supply at least one music track to create library")
    print("--------")

print(track_list)
with open('new_music_library.JSON', 'w') as json_file:
    json.dump(output_dictionary, json_file, indent=4)

with open('externally_changable_setting_options.JSON', 'r') as json_file:
    print(json_file)
    current_settings = json.load(json_file)
    current_settings["settings_track_list"] = track_list
    print(current_settings)

with open('externally_changable_setting_options.JSON', 'w') as json_file:
    json.dump(current_settings, json_file, indent=4)

with open('settings.JSON', 'r') as json_file:
    print(json_file)
    current_settings = json.load(json_file)
    current_settings["settings"]["single_track"] = new_entry["music_title"]
    print(current_settings)
    
with open('settings.JSON', 'w') as json_file:
    json.dump(current_settings, json_file, indent=4)