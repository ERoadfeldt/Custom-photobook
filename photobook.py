"""
Custom photobook program
========================
By: Ethan Roadfeldt
Date: 3/25/2026
Description:
A UI controlled image playback program utilizing tkinter and PIL for UI and image display. Also utilizes playsound3 to add music playback to image displays. 
User settings are saved and maintained through json files, allowing for changes in photo event and available music lists
"""
import tkinter as tk
from sys import exit
from tkinter import ttk
from PIL import ImageTk, Image
import threading
import json
from playsound3 import playsound
import random as rd
import time

def read_json(input_file):
    #reads all json files created for this program and returns the resulting data
    try:
        with open(input_file, 'r') as file:
            data = json.load(file)
            print(data)
            print(type(data))
        return data 
    except FileNotFoundError:
        print("Error: 'data.json' not found. Please ensure the file exists.")
    except json.JSONDecodeError:
        print("Error: Could not decode JSON from 'data.json'. Check for valid JSON syntax.")
    exit

def on_back_button_click():
    #moves the image list backwards and displays the corresponting image when image playback is set to manual. If the end of list is reached the module ignores any further iterations and remains on the first listed image
    global photobook_keys, key_index, colage_list, tk_img, current_photo, resized_img
    new_index = key_index - 1
    if (new_index < 0):
        return
    else:
        key_index = new_index
        current_photo = Image.open(colage_list[photobook_keys[key_index]]["img_location"])
        display_val = colage_list[photobook_keys[key_index]]["display_text"]
        text_widget.delete("1.0", tk.END)
        if ((display_val == 1) or book_settings["settings"]["text_mode"] == "on"):
            frame.itemconfigure(text_window, state='normal')
            text_widget.insert(tk.END, colage_list[photobook_keys[key_index]]["special_note"])
        else:
            frame.itemconfigure(text_window, state='hidden')
        print(current_photo)
        resized_img = current_photo.resize((int(current_photo.width/2), int(current_photo.height/2)), Image.Resampling.LANCZOS)
        while (int(resized_img.width) > parent.winfo_screenwidth() or int(resized_img.height) > parent.winfo_screenheight()):
            print("rescaled")
            resized_img = resized_img.resize((int(resized_img.width/1.5), int(resized_img.height/1.5)), Image.Resampling.LANCZOS)
        tk_img = ImageTk.PhotoImage(resized_img)
        frame.create_image(parent.winfo_screenwidth()/2,parent.winfo_screenheight()/2, image=tk_img)
        print("manually moved images back")

def on_forward_button_click():
    #moves the image list forward and displays the corresponting image when image playback is set to manual. If the end of list is reached the module ignores any further iterations and remains on the last listed image
    global photobook_keys, key_index, colage_list, tk_img, current_photo, resized_img
    new_index = key_index + 1
    if (new_index > len(photobook_keys)-1):
        return
    else:
        key_index = new_index
        current_photo = Image.open(colage_list[photobook_keys[key_index]]["img_location"])
        text_widget.delete("1.0", tk.END)
        display_val = colage_list[photobook_keys[key_index]]["display_text"]
        if ((display_val == 1) or book_settings["settings"]["text_mode"] == "on"):
            frame.itemconfigure(text_window, state='normal')
            text_widget.insert(tk.END, colage_list[photobook_keys[key_index]]["special_note"])
        else:
            frame.itemconfigure(text_window, state='hidden')
        print(current_photo)
        resized_img = current_photo.resize((int(current_photo.width/2), int(current_photo.height/2)), Image.Resampling.LANCZOS)
        while (int(resized_img.width) > parent.winfo_screenwidth() or int(resized_img.height) > parent.winfo_screenheight()):
            print("rescaled")
            resized_img = resized_img.resize((int(resized_img.width/1.5), int(resized_img.height/1.5)), Image.Resampling.LANCZOS)
        tk_img = ImageTk.PhotoImage(resized_img)
        frame.create_image(parent.winfo_screenwidth()/2,parent.winfo_screenheight()/2, image=tk_img)
        print("manually moved images forward")

def on_colage_button_click():
        start_colage()


def on_save_settings_button_click():
        #saves the user's input in the settings menu. if an invalid time is given it will reject the given settings until the error is corrected
        try:
            #variable defaults for settings menu based on current settings file
            float(length_entry_widget.get())
            frame.itemconfigure(length_error_window, state='hidden')
            save_settings()
            exit_settings()
        except ValueError:
            print("invalid collage length given")
            frame.itemconfigure(length_error_window, state='normal')


def on_settings_button_click():
    #switches UI to settings mode
    frame.itemconfigure(save_settings_button_window, state='normal')
    frame.itemconfigure(exit_settings_button_window, state='normal')
    frame.itemconfigure(length_entry_window, state='normal')
    frame.itemconfigure(music_settings_window, state='normal')
    frame.itemconfigure(gallery_text_settings_window, state='normal')
    frame.itemconfigure(music_status_window, state='normal')
    frame.itemconfigure(track_list_window, state='normal')
    frame.itemconfigure(length_entry_label_window, state='normal')
    frame.itemconfigure(music_settings_label_window, state='normal')
    frame.itemconfigure(gallery_text_settings_label_window, state='normal')
    frame.itemconfigure(music_status_label_window, state='normal')
    frame.itemconfigure(track_list_label_window, state='normal')
    frame.itemconfigure(control_label_window, state='normal')
    frame.itemconfigure(control_list_window, state='normal')
    frame.itemconfigure(event_list_window, state='normal')
    frame.itemconfigure(event_label_window, state='normal')
    frame.itemconfigure(sorting_settings_window, state='normal')
    frame.itemconfigure(sorting_settings_label_window, state='normal')
    frame.itemconfigure(settings_button_window, state='hidden')
    frame.itemconfigure(colage_button_window, state='hidden')
    frame.itemconfigure(generate_button_window, state='hidden')
    frame.itemconfigure(hide_text_button_window, state='hidden')
    frame.itemconfigure(show_text_button_window, state='hidden')
    print("switched to settings menu")


def on_exit_button_click():
    #exits program when UI exit button is clicked
    exit()


def exit_settings():
    #resets UI to main menu mode and resets any text the user may have entered in the settings menu
    frame.itemconfigure(save_settings_button_window, state='hidden')
    frame.itemconfigure(exit_settings_button_window, state='hidden')
    frame.itemconfigure(length_entry_window, state='hidden')
    frame.itemconfigure(music_settings_window, state='hidden')
    frame.itemconfigure(gallery_text_settings_window, state='hidden')
    frame.itemconfigure(music_status_window, state='hidden')
    frame.itemconfigure(track_list_window, state='hidden')
    frame.itemconfigure(length_entry_label_window, state='hidden')
    frame.itemconfigure(music_settings_label_window, state='hidden')
    frame.itemconfigure(gallery_text_settings_label_window, state='hidden')
    frame.itemconfigure(control_label_window, state='hidden')
    frame.itemconfigure(control_list_window, state='hidden')
    frame.itemconfigure(event_list_window, state='hidden')
    frame.itemconfigure(event_label_window, state='hidden')
    frame.itemconfigure(music_status_label_window, state='hidden')
    frame.itemconfigure(track_list_label_window, state='hidden')
    frame.itemconfigure(sorting_settings_window, state='hidden')
    frame.itemconfigure(sorting_settings_label_window, state='hidden')
    frame.itemconfigure(colage_button_window, state='normal')
    frame.itemconfigure(settings_button_window, state='normal')
    frame.itemconfigure(generate_button_window, state='normal')
    frame.itemconfigure(hide_text_button_window, state='normal')
    frame.itemconfigure(show_text_button_window, state='hidden')
    try:
        float(length_entry_widget.get())
    except ValueError:    
        frame.itemconfigure(length_error_window, state='hidden')
        length_entry_widget.delete(0,"end")
        length_entry_widget.insert(0, book_settings["settings"]["colage_length"])

def iterate_colage():
    #controls the image playback when movement_mode is set to automatic. Will loop through the generated colage until the specified time length is passed or the user pushes the exit button. Will loop forever if the aloted time is -1, and a replacement iterator is created if the current one is exhausted before time is reached
    global iterable_colage_list, tk_img, current_photo, resized_img, colage_active, book_settings, start_time, colage_list, colage_active
    try:
        print("moved to next image")
        if((book_settings["settings"]["colage_length"] > (time.time()-start_time) or book_settings["settings"]["colage_length"] == -1) and colage_active):
            if (colage_active):
                img = next(iterable_colage_list)
                print("iteration item:")
                print(img)
                current_photo = Image.open(colage_list[img]["img_location"])
                text_widget.delete("1.0", tk.END)
                display_val = colage_list[img]["display_text"]
                print(display_val)
                if ((display_val == 1) or book_settings["settings"]["text_mode"] == "on"):
                    frame.itemconfigure(text_window, state='normal')
                    text_widget.insert(tk.END, colage_list[img]["special_note"])
                else:
                    frame.itemconfigure(text_window, state='hidden')
                print(current_photo.width)
                resized_img = current_photo.resize((int(current_photo.width/2), int(current_photo.height/2)), Image.Resampling.LANCZOS)
                while (int(resized_img.width) > parent.winfo_screenwidth() or int(resized_img.height) > parent.winfo_screenheight()):
                    print("rescaled")
                    resized_img = resized_img.resize((int(resized_img.width/1.5), int(resized_img.height/1.5)), Image.Resampling.LANCZOS)
                tk_img = ImageTk.PhotoImage(resized_img)
                frame.create_image(parent.winfo_screenwidth()/2,parent.winfo_screenheight()/2, image=tk_img)
                parent.after(10000, iterate_colage)
            else:
                end_colage()
                return
        else:
                end_colage()
                return
    except StopIteration:
        if (book_settings["settings"]["colage_length"] <= (time.time()-start_time) or book_settings["settings"]["colage_length"] == -1):
            iterable_colage_list = iter(colage_list)
            iterate_colage()
        else:
            end_colage()
        return

def set_text_display():
    #generates a randomized list of 0's and 1's that are added to the current colage, done to allow randomization of displayed messages
    global colage_list
    for key in colage_list.keys():
        display_val = rd.randint(0,1)
        colage_list[key]["display_text"] = display_val
        print(colage_list[key]["display_text"])

def wipe_text_display():
    #deletes the current list of randomized values generated by set_text_display, done to avoid crossover between multiple generated colages
    global colage_list
    for key in colage_list.keys():
        colage_list[key]["display_text"] = 0

def start_colage():
    #initializes the image display by swapping active UI components amd then sets the starting image based on user's settings. If movement_mode is manual the module retains control and allows the user to scroll through images as desired, otherwise passes control to iterate_colage
    global music_thread, text_window, frame, colage_button_window, colage_active, book_settings, start_time, key_index, photobook_keys, tk_img, current_photo, resized_img
    start_time = time.time()
    key_index = 0
    print(book_settings)
    colage_active = True
    colage_button.config(state="disabled")
    frame.itemconfigure(text_window, state='normal')
    frame.itemconfigure(colage_button_window, state='hidden')
    frame.itemconfigure(interupt_button_window, state='normal')
    frame.itemconfigure(generate_button_window, state='hidden')
    frame.itemconfigure(settings_button_window, state='hidden')
    frame.itemconfigure(hide_text_button_window, state='hidden')
    frame.itemconfigure(show_text_button_window, state='hidden')
    print("started colage")
    if (book_settings["settings"]["movement_mode"] == "manual"):
        frame.itemconfigure(forward_button_window, state='normal')
        frame.itemconfigure(back_button_window, state='normal')
        print(photobook_keys)
        current_photo = Image.open(colage_list[photobook_keys[key_index]]["img_location"])
        
        text_widget.delete("1.0", tk.END)
        display_val = colage_list[photobook_keys[key_index]]["display_text"]
        if ((display_val == 1) or book_settings["settings"]["text_mode"] == "on"):
            frame.itemconfigure(text_window, state='normal')
            text_widget.insert(tk.END, colage_list[photobook_keys[key_index]]["special_note"])
        else:
            frame.itemconfigure(text_window, state='hidden')
        print(current_photo)
        resized_img = current_photo.resize((int(current_photo.width/2), int(current_photo.height/2)), Image.Resampling.LANCZOS)
        tk_img = ImageTk.PhotoImage(resized_img)
        frame.create_image(parent.winfo_screenwidth()/2,parent.winfo_screenheight()/2, image=tk_img)
    else:
        iterate_colage()
    if (book_settings["settings"]['music_active']):
        music_thread = threading.Thread(target=play_music)
        music_thread.daemon = True
        music_thread.start()


def stop_music(theme):
    #sub module which stops the music being played and forces the music thread to close
    global loop_status
    loop_status = False
    theme.stop()


def end_colage():
    #stops the photo collage when one of the stop conditions is reached, resets program to main menu
    global iterable_colage_list, tk_img, current_photo, resized_img, text_window, frame, colage_active, colage_list, key_index, menu_text_window
    colage_active = False
    key_index = 0
    print("ended colage")
    current_photo = Image.open("cover_photo.png")
    resized_img = current_photo.resize(((parent.winfo_screenwidth(),parent.winfo_screenheight())), Image.Resampling.LANCZOS)
    tk_img = ImageTk.PhotoImage(resized_img)
    frame.create_image(parent.winfo_screenwidth()/2,parent.winfo_screenheight()/2, image=tk_img)
    menu_text_window = frame.create_text(frame.winfo_reqwidth() / 2, 50, text=Menu_text, font=("calibre", 40))
    iterable_colage_list = iter(colage_list)
    if (book_settings["settings"]['music_active']):
        stop_music(music_theme)
    text_widget.delete("1.0", tk.END)
    frame.itemconfigure(text_window, state='hidden')
    colage_button.config(state="normal")
    frame.itemconfigure(colage_button_window, state='normal')
    frame.itemconfigure(interupt_button_window, state='hidden')
    frame.itemconfigure(generate_button_window, state='normal')
    frame.itemconfigure(settings_button_window, state='normal')
    frame.itemconfigure(forward_button_window, state='hidden')
    frame.itemconfigure(back_button_window, state='hidden')
    frame.itemconfigure(hide_text_button_window, state='normal')
    frame.itemconfigure(show_text_button_window, state='hidden')


def save_settings():
    #saves settings recieved from UI input, called when the "save and exit" button on the UI settings menu is used
    global book_settings, colage_list
    length_setting = tk.IntVar(value = length_entry_widget.get())
    music_setting = tk.StringVar(value = music_settings_box.get())
    text_setting = tk.StringVar(value = gallery_text_settings_box.get())
    playback_setting = tk.BooleanVar(value = music_status_box.get())
    track_setting = tk.StringVar(value = track_list_box.get())
    control_setting = tk.StringVar(value = control_list_box.get())
    event_setting = tk.StringVar(value = event_list_box.get())
    sort_setting = tk.StringVar(value = sorting_list_box.get())
    new_book_settings = book_settings
    new_book_settings["settings"]['colage_length'] = length_setting.get()
    new_book_settings["settings"]['music_active'] = playback_setting.get()
    new_book_settings["settings"]['text_mode'] = text_setting.get()
    new_book_settings["settings"]['music_mode'] = music_setting.get()
    new_book_settings["settings"]['single_track'] = track_setting.get()
    new_book_settings["settings"]['movement_mode'] = control_setting.get()
    new_book_settings["settings"]['specific_event'] = event_setting.get()
    new_book_settings["settings"]['display_mode'] = sort_setting.get()
    print(new_book_settings)
    json_str = json.dumps(book_settings, indent=4)
    with open("settings.JSON", "w") as f:
        f.write(json_str)
    book_settings = new_book_settings
    colage_list = generate_colage()


def generate_colage():
    #Generates the played photo collage based on input settings
    global iterable_colage_list, book_settings, photobook_keys, colage_list
    colage_mode = book_settings["settings"]['display_mode']
    event_mode = book_settings["settings"]['specific_event']
    text_mode = book_settings["settings"]['text_mode']
    photo_list = read_json("photo_library.JSON")
    new_list = read_json("photo_library.JSON")
    if (event_mode != "all"):
        for key in photo_list:
            if(new_list[key]["event"] != event_mode):
                del new_list[key]
        photo_list = new_list
    if (colage_mode == "random"):
        photo_array = list(photo_list.items())
        rd.shuffle(photo_array)
        photo_list = dict(photo_array)
        iterable_colage_list = iter(photo_list)
    print(photo_list)
    colage_list = photo_list
    if (text_mode == "random"):
        set_text_display()
    elif (text_mode == "off"):
        wipe_text_display()
        
    photobook_keys = list(photo_list.keys())
    print("generated colage")
    return photo_list


def loop_theme(track):
    #sub module responsible for looping a single theme, recursively plays the same theme over and over again
    global music_theme
    global loop_status
    music_theme.wait()
    if loop_status:
        music_theme = playsound(track["music_location"], block=False)
        loop_theme(track)
    else:
        print("thread ended")
        return


def play_music():
    #initializes music system, handles music playing when not looping one them, otherwise passes music control to loop_theme
    global colage_active
    track_list = read_json("music_library.JSON")
    single_track = book_settings["settings"]['single_track']
    if (book_settings["settings"]['music_mode'] == "random_all" or book_settings["settings"]['music_mode'] == "random_looping"):
        track_array = list(track_list.items())
        rd.shuffle(track_array)
        track_list = dict(track_array)
        print(track_list.keys())
        if (book_settings["settings"]['music_mode'] == "random_looping"):
            single_track = track_list[list(track_list.keys())[0]]["music_title"]

    if (book_settings["settings"]['music_mode'] == "looping" or book_settings["settings"]['music_mode'] == "random_looping"):
        print("music is looping")
        for key, value in track_list.items():
            print(value)
            print(single_track)
            if value["music_title"] == single_track:
                track = track_list[key]
                break
        global music_theme
        music_theme = playsound(track["music_location"], block=False)
        print("playing music")
        global loop_status
        loop_status = True
        loop_theme(track)
    elif (book_settings["settings"]['music_mode'] == "all" or book_settings["settings"]['music_mode'] == "random_all"):
        while (colage_active):
            for key, value in track_list.items():
                if not colage_active:
                    break
                print(key)
                music_theme = playsound(value["music_location"], block=False)
                music_theme.wait()

def hide_text():
    # hides main menu text and switches active text button
    frame.itemconfigure(show_text_button_window, state='normal')
    frame.itemconfigure(hide_text_button_window, state='hidden')
    frame.itemconfigure(menu_text_window, state='hidden')

def show_text():
    # shows main menu text and switches active text button
    frame.itemconfigure(show_text_button_window, state='hidden')
    frame.itemconfigure(hide_text_button_window, state='normal')
    frame.itemconfigure(menu_text_window, state='normal')

#inital settings/generation stuff to allow the program to run by default
colage_active = False
book_settings = read_json("settings.JSON")
colage_list = generate_colage()
iterable_colage_list = iter(colage_list)
music_settings_list = ["looping", "all","random_looping","random_all"]
gallery_text_settings_list = ["random", "on", "off"]
music_status_list = [True, False]
sorting_status_list = ["random", "default"]
settings_control_list = ["manual", "automatic"]

#load externally changable settings, done to allow changes in Main menu text, photo event list, and available music tracks without needing to regenerate a new application
external_settings = read_json("externally_changable_setting_options.json")
settings_track_list = external_settings["settings_track_list"]
event_list = external_settings["event_list"]
Menu_text = external_settings["Menu_text"]

#setting up the UI frame
parent = tk.Tk()
parent.title("Photobook frame")
parent.geometry(f"{parent.winfo_screenwidth()}x{parent.winfo_screenheight()}")
parent.overrideredirect(1)
parent.state('zoomed')
frame = tk.Canvas(parent, width=parent.winfo_screenwidth(), height=parent.winfo_screenheight(), bg="black", borderwidth=0, highlightthickness=0)
frame.pack()

#defining all interactive components of the UI
colage_button = tk.Button(parent, text="Start images", command=on_colage_button_click, bg="grey")
settings_button = tk.Button(parent, text="Change settings", command=on_settings_button_click, bg="grey")
generate_button = tk.Button(parent, text="generate new collage", command=generate_colage, bg="grey")
exit_button = tk.Button(parent, text="Exit program", command=on_exit_button_click, bg="grey")
stop_colage_button = tk.Button(parent, text="Stop viewing", command=end_colage, bg="grey")
text_widget  = tk.Text(parent, height = 8, width = 30, bg='black', fg="#53D3B0", borderwidth=0, wrap=tk.WORD)
length_entry_widget = tk.Entry(parent)
music_settings_box = ttk.Combobox(parent, values=music_settings_list, state="readonly")
gallery_text_settings_box = ttk.Combobox(parent, values=gallery_text_settings_list, state="readonly")
music_status_box = ttk.Combobox(parent, values=music_status_list, state="readonly")
track_list_box = ttk.Combobox(parent, values=settings_track_list, state="readonly")
control_list_box = ttk.Combobox(parent, values=settings_control_list, state="readonly")
event_list_box = ttk.Combobox(parent, values=event_list, state="readonly")
sorting_list_box = ttk.Combobox(parent, values=sorting_status_list, state="readonly")
save_settings_button = tk.Button(parent, text="Save and exit", command=on_save_settings_button_click, bg="grey")
exit_settings_button = tk.Button(parent, text="Exit without saving", command=exit_settings, bg="grey")
back_image_button = tk.Button(parent, text="Previous photo", command=on_back_button_click, bg="grey")
forward_image_button = tk.Button(parent, text="Next photo", command=on_forward_button_click, bg="grey")
show_menu_text = tk.Button(parent, text="Show text", command=show_text, bg="grey")
hide_menu_text = tk.Button(parent, text="hide text", command=hide_text, bg="grey")

#text lables for settings menu
length_entry_label = tk.Label(parent, text = 'length of collage (seconds)', font=('calibre',10, 'bold'))
length_error_label = tk.Label(parent, text = 'please give a numerical length, numbers only', font=('calibre',10, 'bold'))
music_settings_label = tk.Label(parent, text = 'music library playback options', font=('calibre',10, 'bold'))
gallery_text_settings_label = tk.Label(parent, text = 'gallery comment display options', font=('calibre',10, 'bold'))
music_status_label = tk.Label(parent, text = 'Music on', font=('calibre',10, 'bold'))
track_list_label = tk.Label(parent, text = 'Single looping track selection', font=('calibre',10, 'bold'))
control_list_label = tk.Label(parent, text = 'collage control mode', font=('calibre',10, 'bold'))
event_list_label = tk.Label(parent, text = 'specific event group', font=('calibre',10, 'bold'))
sorting_list_label = tk.Label(parent, text = 'image sorting options', font=('calibre',10, 'bold'))

#default values for dropdown boxes from settings file
length_entry_widget.insert(0, book_settings["settings"]["colage_length"])
music_settings_box.set(str(book_settings["settings"]["music_mode"]))
gallery_text_settings_box.set(book_settings["settings"]["text_mode"])
music_status_box.set(str(book_settings["settings"]["music_active"]))
track_list_box.set(book_settings["settings"]["single_track"])
control_list_box.set(book_settings["settings"]["movement_mode"])
event_list_box.set(book_settings["settings"]["specific_event"])
sorting_list_box.set(book_settings["settings"]["display_mode"])

#UI component window placement (and hidding where needed)
colage_button_window = frame.create_window(70, 30, window=colage_button)
save_settings_button_window = frame.create_window(70, 30, window=save_settings_button)
settings_button_window = frame.create_window(70, 60, window=settings_button)
exit_settings_button_window = frame.create_window(70, 60, window=exit_settings_button)
generate_button_window = frame.create_window(70, 90, window=generate_button)
frame.create_window(parent.winfo_screenwidth() - 60, 30, window=exit_button)
show_text_button_window = frame.create_window(parent.winfo_screenwidth() - 60, 60, window=show_menu_text)
hide_text_button_window = frame.create_window(parent.winfo_screenwidth() - 60, 60, window=hide_menu_text)
text_window = frame.create_window( parent.winfo_screenwidth()-160, 7*parent.winfo_screenheight()/8, window=text_widget)
interupt_button_window = frame.create_window(parent.winfo_screenwidth() - 60, 60, window=stop_colage_button)
length_entry_window = frame.create_window(parent.winfo_screenwidth()/2, parent.winfo_screenheight()/8-30, window=length_entry_widget)
length_entry_label_window = frame.create_window(parent.winfo_screenwidth()/2, parent.winfo_screenheight()/8-60, window=length_entry_label)
length_error_window = frame.create_window(parent.winfo_screenwidth()/2 + 240, parent.winfo_screenheight()/8-30, window=length_error_label)
music_settings_window = frame.create_window(parent.winfo_screenwidth()/2, 2*parent.winfo_screenheight()/8-30, window=music_settings_box)
music_settings_label_window = frame.create_window(parent.winfo_screenwidth()/2, 2*parent.winfo_screenheight()/8-60, window=music_settings_label)
gallery_text_settings_window = frame.create_window(parent.winfo_screenwidth()/2, 3*parent.winfo_screenheight()/8-30, window=gallery_text_settings_box)
gallery_text_settings_label_window = frame.create_window(parent.winfo_screenwidth()/2, 3*parent.winfo_screenheight()/8-60, window=gallery_text_settings_label)
sorting_settings_window = frame.create_window(parent.winfo_screenwidth()/2, 4*parent.winfo_screenheight()/8-30, window=sorting_list_box)
sorting_settings_label_window = frame.create_window(parent.winfo_screenwidth()/2, 4*parent.winfo_screenheight()/8-60, window=sorting_list_label)
music_status_window = frame.create_window(parent.winfo_screenwidth()/2, 5*parent.winfo_screenheight()/8-30, window=music_status_box)
music_status_label_window = frame.create_window(parent.winfo_screenwidth()/2, 5*parent.winfo_screenheight()/8-60, window=music_status_label)
track_list_window = frame.create_window(parent.winfo_screenwidth()/2, 6*parent.winfo_screenheight()/8-30, window=track_list_box)
track_list_label_window = frame.create_window(parent.winfo_screenwidth()/2, 6*parent.winfo_screenheight()/8-60, window=track_list_label)
control_list_window = frame.create_window(parent.winfo_screenwidth()/2, 7*parent.winfo_screenheight()/8-30, window=control_list_box)
control_label_window = frame.create_window(parent.winfo_screenwidth()/2, 7*parent.winfo_screenheight()/8-60, window=control_list_label)
event_list_window = frame.create_window(parent.winfo_screenwidth()/2, parent.winfo_screenheight()-60, window=event_list_box)
event_label_window = frame.create_window(parent.winfo_screenwidth()/2, parent.winfo_screenheight()-90, window=event_list_label)
forward_button_window = frame.create_window(parent.winfo_screenwidth() - 60, parent.winfo_screenheight()/2, window=forward_image_button)
back_button_window = frame.create_window(60, parent.winfo_screenheight()/2, window=back_image_button)

#setting initial states of all components
frame.itemconfigure(text_window, state='hidden')
frame.itemconfigure(interupt_button_window, state='hidden')
frame.itemconfigure(save_settings_button_window, state='hidden')
frame.itemconfigure(exit_settings_button_window, state='hidden')
frame.itemconfigure(length_entry_window, state='hidden')
frame.itemconfigure(length_error_window, state='hidden')
frame.itemconfigure(music_settings_window, state='hidden')
frame.itemconfigure(gallery_text_settings_window, state='hidden')
frame.itemconfigure(music_status_window, state='hidden')
frame.itemconfigure(track_list_window, state='hidden')
frame.itemconfigure(control_list_window, state='hidden')
frame.itemconfigure(length_entry_label_window, state='hidden')
frame.itemconfigure(music_settings_label_window, state='hidden')
frame.itemconfigure(gallery_text_settings_label_window, state='hidden')
frame.itemconfigure(music_status_label_window, state='hidden')
frame.itemconfigure(track_list_label_window, state='hidden')
frame.itemconfigure(control_label_window, state='hidden')
frame.itemconfigure(event_list_window, state='hidden')
frame.itemconfigure(event_label_window, state='hidden')
frame.itemconfigure(sorting_settings_window, state='hidden')
frame.itemconfigure(sorting_settings_label_window, state='hidden')
frame.itemconfigure(forward_button_window, state='hidden')
frame.itemconfigure(back_button_window, state='hidden')
frame.itemconfigure(show_text_button_window, state='hidden')

#setting the cover image and initiating the main program loop
current_photo = Image.open("cover_photo.png")
resized_img = current_photo.resize(((parent.winfo_screenwidth(),parent.winfo_screenheight())), Image.Resampling.LANCZOS)
tk_img = ImageTk.PhotoImage(resized_img, size=(parent.winfo_screenwidth(),parent.winfo_screenheight()))
frame.create_image(parent.winfo_screenwidth()/2,parent.winfo_screenheight()/2, image=tk_img)
menu_text_window = frame.create_text(frame.winfo_reqwidth() / 2, 50, text=Menu_text, font=("calibre", 40))
parent.mainloop()

#making sure the music is halted so the program doesn't get stuck
try:
    stop_music(music_theme)
except:
    exit()