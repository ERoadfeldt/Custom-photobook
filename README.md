Custom photobook program
========================
By: Ethan Roadfeldt
Date: 3/25/2026

Needed libraries: 
tkinter
sys 
PIL
threading
json
playsound3
random
time
os
json

This was a project I created as a christmas gift for my partner, so the main program (Photobook.py) is intended to be self contained and easy to use. It utilizes tkinter and PIL for UI and image display as well as playsound3 to add music playback to image displays.
Alongside the main Photobook program I've included a couple of helper scripts I designed to make the Photobook easy to add, change, or remove images from. These include:

quick_img_converter.py: a barebones script that reads the contents of the "pictures" directory and converts all images within into the PNG format. This is nessesary to work with the limitations of tkinter and PIL and should be used before pictures are sorted into folders.

library_builder.py: a JSON builder script that reads the contents of the "pictures" dictionary. It then uses each folder found within the directory as the "event" identifier each image is sorted by (for example "pets" or "relatives") and will output a new JSON file named "new_photo_library.JSON".
    
    NOTE: The list of found folders will be written to the "externally_changable_setting_options.json" file under the "event_list" tag, this controls what the main program displays in the settings menu for available event sorting options

music_library_builder.py: a JSON builder script that reads the contents of the "music" dictionary. It will use the filenames of each music track directly and does not need to be organized into folders like the photo library
        
        NOTE: all music files need to be in the MP3 format due to the limitations of the playsound3 library. The music player does not support any other type
        
        NOTE: The list of found folders will be written to the "externally_changable_setting_options.json" file under the "settings_track_list" tag, this controls what the main program displays in the settings menu for available music selection options
        
        NOTE: it is technically possible to run the program without a music library. To do this set the "Music on" setting in the options menue to false and the program will ignore the library or lack of libary entirely. This is not recommended as the program will crash if music is turned on without a library or valid music files


How to use:


SETTING UP NEW IMAGES
1. place all images you wish to add to your photobook into the "pictures" dictonary and run the quick_img_converter script to convert them into PNG files.

2. Sort all PNG files in the pictures dictonary into folders. The names of these folders will be used by the program to organize and identify images

3. Run the library_builder script. This will utilize the folders you've created to generate a new JSON dictionary named "new_photo_library.JSON" listing all the found images in the format the photobook program expects.

4. (optional) if you wish you can open "new_photo_library.JSON" and confirm your images have been correctly sorted, with the "event" tag specifying where each image has been sorted. to change where an image has been sorted simply take the image out of the folder and place it in a new one, then run the library_builder script again.

5. (optional) while in the new_photo_library file you can add a note to each image in the "special_note" tag. This is not required and the program will ignore the tag if it is empty, but if a note is given the program will display it with the image depending on the currect photo playback settings in the main program

6. Once you are satisfied with your image sorting and special notes simply rename "new_photo_library.JSON" to "photo_library.JSON" and the main program will utilize it during playback
    
    NOTE: to change the title image on the main menu place an image named "cover_photo" into the program's root folder. This image also needs to be in the PNG format so include it with the rest of your library in the first step before placing it in the root folder.



SETTING UP MUSIC
1. convert all desired tracks into the MP3 format and give the files easily identifiable names, these can/will be used in the main program to select which track to playback

2. place all MP3 files into the "music" folder. No additional folders or other changes are needed

3. run the music_library_builder script. This will scan the music folder for files and generate a JSON dictonary named "new_music_library.JSON" which will list the file locations and display names of each track. 

4. (optional) open "new_music_library.JSON" and ensure all music tracks have identifyable names. These can be changed by changing the file name of each track and running the music_library_builder script again

5. Once all tracks have a desired name simply rename "new_music_library.JSON" to "music_library.JSON" and the main program will utilize it during playback


RUNNING THE PHOTOBOOK PROGRAM
1. Open the main photobook.py file and the program will initialize to the main menu. The user will see "start images", "change settings", and "generate new collage" in the top left corner, the exit button in the top right corner, and an option to hide the main menu text below the exit button.

2. to start displaying images hit the "start images" button, this will initiate the main photobook loop based on the current settings given by the user and place a new "stop viewing" button in the top right corner which can be used to force end the current image loop at any time.
    
    NOTE: if the photobook is in manual mode buttons to move the images forward or back will be placed on the left or right of the user's screen. Use these to progress through your photobook as you please

3. to generate a new collage without changing settings hit the "generate new collage" button, this will automatically generate a new list of images based on the user's settings and can immediately be viewed again using the "start images" button

4. to exit the program at any time hit the "Exit program" button in the top right, this will immediately close the program from any state including any crashed state.


ADJUSTING IMAGE DISPLAY SETTINGS
1. to make changes in how the Photobook organizes and displays images click the "change settings" button, this will open the program's options menu and allow the user to make adjustments to the following options:

    length of collage: specifies how many seconds the photobook should loop through images for, input -1 to allow for none-stop playback. ignored if the "collage control mode" setting is set to manual

    music library playback: specifies how to utilize the found music library. the "looping" option will loop through the single track specified in the "single looping track selection" setting, the "all" option will play each track in sequential order, "random_looping" will ignore the single track setting and pick a random track in the list to loop indefinitely, and the "random_all" option will randomize the order of music tracks before playing through them

    gallery comment display options: This setting utilizes the "special_note" tag for each image. "the random" setting will randomize if a given comment is displayed or not, the "on" option will display all given comments during playback, and the "off" option will ignore all given comments
        
        NOTE: comments are not required for all images, any empty notes are ignored by the program and can be filled as the user sees fit

    image sorting options: specifies the order images should be viewed in, "random" will randomize the image sorting before playback and "default" will display them in the order of the photo_library file

    Music on: specifies if music should play or not, "True" for yes and "False" for none

    single looping track selection: specifies the track to be played if the "music library playback" setting is set to looping, this setting is ignored in all other cases

    collage control mode: changes the way image playback is controlled. If set to "automatic" the program will loop through each image automatically for the length of time given in the "length of collage" setting, and if set to "manual" the user can move through images using buttons on the left and right sides of the screen during playback

    specific event group: specifies which sorting group(s) the image playback should loop through. "all" will loop through every image in the photo library, and selecting any other listed option will display only that sorting group. All groups are defined by the folders the user named durring ther photo library creation process lined out above

2. Once you have adjusted the settings as desired simply press the "save and exit" button to save all changes and automatically generate a new image collage with the new settings before returning to the main menu.

3. (optional) if you decide not to change settings hit the "exit without saving" button to return to the main menu and discard the new settings

4. (optional) to change the text displayed on the main menu open the "externally_changable_setting_options" file and edit the text listed in the "Menu_text" tag. changes will not be displayed until the program is restarted