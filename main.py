#!/usr/bin/env python3

import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, Gdk

import math
import shutil
import subprocess
from pathlib import Path

# Search this program's directory
BASE_DIR = Path(__file__).parent
images_path = BASE_DIR / "images" / "drive-harddisk1.png"
# Declare program variables:
mount_point = "/"

# Check disk usage for root filesystem
disk_usage = shutil.disk_usage(mount_point)

# Get total disk, free disk and occupied disk
total_disk = disk_usage.total / (1024**3) # convert Bytes to GB
free_disk = disk_usage.free / (1024**3)
taken_disk = total_disk - free_disk 

percent_taken = (taken_disk / total_disk) * 100
percent_left = 100 - int(percent_taken)

# find the device being analyzed
device_name = subprocess.check_output(
    ["findmnt", "-n", "-o", "SOURCE", mount_point], text=True
).strip()

free_disk_message = f"{free_disk:.1f} GB free of {total_disk:.2f} GB"

class MainWindow(Gtk.ApplicationWindow):
    def __init__(self, app):
        super().__init__(application=app)

        self.set_title("Local disk")
        self.set_default_size(330, 260) # width, height
        self.set_icon_name("disk-free-viewer")

        # create vertical container to our widgets
        vertical_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        vertical_box.set_halign(Gtk.Align.CENTER)
        vertical_box.set_valign(Gtk.Align.CENTER)

        vertical_box.add_css_class("vertical-box")

        # frame to place the disk icon inside
        disk_frame = Gtk.Box()
        disk_frame.set_size_request(48, 48)
        disk_frame.set_halign(Gtk.Align.CENTER)
        disk_frame.set_valign(Gtk.Align.CENTER)

        # Create disk_image widget
        disk_image = Gtk.Picture.new_for_filename(str(images_path))
        disk_image.set_size_request(32, 32)
        disk_image.set_can_shrink(True)
        disk_frame.append(disk_image) # append image to its frame

        # Create device's title label
        device_name_label = Gtk.Label(label=device_name)

        # create the progressbar
        progressbar = Gtk.ProgressBar()
        progressbar.set_fraction(percent_taken/100) # (/100: fit in 0.0 - 1.0)
        progressbar.set_show_text(True)
        progressbar.set_halign(Gtk.Align.CENTER)
        progressbar.set_valign(Gtk.Align.CENTER)

        # create free disk message label
        free_disk_label = Gtk.Label(label=free_disk_message)

        # append disk image followed by the progressbar
        vertical_box.append(disk_frame)
        vertical_box.append(progressbar)
        vertical_box.append(device_name_label)
        vertical_box.append(free_disk_label)

        self.set_child(vertical_box)

class MyApp(Gtk.Application):
    def __init__(self):
        super().__init__(application_id="com.gabrielcamara3526.diskfreeviewer")

    def do_activate(self):
        window = MainWindow(self)
        window.present()

app = MyApp()
app.run()
