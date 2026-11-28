


import serial
import time

import fluidsynth

synth = fluidsynth.Synth()
synth.start()

soundfont_id = synth.sfload("your_piano.sf2")
synth.program_select(0, soundfont_id, 0, 0)

import numpy as np
import matplotlib.pyplot as plt

import os

# Find the folder containing this Python file
dll_folder = os.path.dirname(os.path.abspath(__file__))

# Make FluidSynth discoverable on Windows
os.environ["PATH"] = dll_folder + os.pathsep + os.environ["PATH"]

# Register the folder for Windows DLL loading
_dll_handle = os.add_dll_directory(dll_folder)

from pypiano import Instrument, Piano
from mingus.containers import Bar, Note, NoteContainer


COLORMAP = "inferno"
NEAR = 100
FAR = 1000

board = serial.Serial("COM11", 460800, timeout=2)
time.sleep(2)

grid = np.zeros((8, 8))

# -------------------
# This is settings for making very pretty or very ugly
# -------------------

plt.ion()  # setting up the visualisation

# Maincolours
BACKGROUND = "#2d2d2d"
BAR = "#959595"
TEXT = "#858585"
COLORBAR = "#868687"

fig, ax = plt.subplots(figsize=(5, 4)) # window size !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! 

fig.patch.set_facecolor(BACKGROUND)
ax.set_facecolor(BAR)

# Colorss
cmap = plt.colormaps[COLORMAP].copy()
cmap.set_bad("#252b30")

empty_grid = np.full((8, 8), np.nan)

image = ax.imshow(
    empty_grid,
    cmap=cmap,
    vmin=0,
    vmax=1,
    interpolation="nearest"
)

# Titleeeee
ax.set_title(
    "SHADOW ORCHESTRA // BE IMPRESSED",
    color=TEXT,
    fontsize=15,
    fontfamily="monospace",
    fontweight="bold",
    pad=20
)

ax.set_xlabel(
    "X POSITION",
    color=TEXT,
    fontfamily="monospace"
)

ax.set_ylabel(
    "Y POSITION",
    color=TEXT,
    fontfamily="monospace"
)

# Sensor positions
ax.set_xticks(range(8))
ax.set_yticks(range(8))

ax.set_xticks(np.arange(-0.5, 8, 1), minor=True)
ax.set_yticks(np.arange(-0.5, 8, 1), minor=True)

ax.grid(
    which="minor", color=TEXT, linewidth=0.8
)

ax.tick_params(
    colors=TEXT, which="both", bottom=False, left=False
)

# Color bar
colorbar = fig.colorbar(image, ax=ax)

colorbar.set_label(
    "Distance / Proximity", color=TEXT, fontfamily="monospace"
)

colorbar.ax.tick_params(colors=TEXT)
colorbar.outline.set_edgecolor(COLORBAR)

colorbar.set_ticks([0, 0.5, 1])
colorbar.set_ticklabels(["FAR", "MID", "NEAR"])

fig.tight_layout()
plt.show(block=False)


#music!!!

NOTES = ["C-4", "D-4", "E-4", "F-4",
         "G-4", "A-4", "B-4", "C-5"]


#hand pos

def get_hand_position(normalized):

    # Ignore very weak proximity readings
    weights = np.clip(normalized.filled(0) - 0.15, 0, None)

    # Check whether anything is detected
    if weights.max() < 0.10:
        return None

    # Calculate the weighted horizontal position
    columns = np.arange(8)

    column_strength = weights.sum(axis=0)
    total_strength = column_strength.sum()

    if total_strength == 0:
        return None

    position = np.sum(columns * column_strength) / total_strength

    return position


def get_note(position):

    if position is None:
        return None

    index = int(round(position))
    index = np.clip(index, 0, 7)

    return NOTES[index]


# -------------------
# MAIN PROGRAM
# -------------------

last_note = None

try:

    with Piano() as p:

        # Play a simple C-4 via audio; play() returns when the note has sounded for a second
        #note = ("C-4")
        #p.play(note, duration=2, velocity=80)
        #p.play("C-4")
        bar = Bar()
        for name in ("C-4", "E-4", "G-4", "C-5"):
            bar.place_notes(name, 4)
        p.play(bar, bpm=100, velocity=50)
        p.play("C-4")
        p.play("E", duration=10, velocity=40)

        while plt.fignum_exists(fig.number):

            # decode() transfers the data into text
            # strip() removes extra spaces and line endings
            line = board.readline().decode("utf-8").strip()

            if not line:
                plt.pause(0.001)
                continue

            try:
                values = [int(x) for x in line.split(",")]

                if len(values) != 64:
                    continue

                grid = np.array(values).reshape(8, 8)

                # Hide zones with no detected target
                display_grid = np.ma.masked_equal(grid, -1)

                # Convert distances into values from 0 to 1
                normalized = (FAR - display_grid) / (FAR - NEAR)

                normalized = np.ma.clip(normalized, 0, 1)

                # -------------------
                # MUSIC DETECTION
                # -------------------

                position = get_hand_position(normalized)
                note = get_note(position)

                if note is not None and note != last_note:
                    p.play(note, duration=0.2, velocity=60)
                    last_note = note

                elif note is None:
                    last_note = None

                # -------------------
                # VISUALISATION
                # -------------------

                # Update the visualisation
                image.set_data(normalized)

                fig.canvas.draw_idle()
                plt.pause(0.001)

            except ValueError:
                continue

finally:
    board.close()
    plt.close(fig)


with Piano() as p:
    # Play a simple C-4 via audio; play() returns when the note has sounded for a second
    #note = ("C-4")
    #p.play(note, duration=2, velocity=80)
    #p.play("C-4")
    bar = Bar()
    for name in ("C-4", "E-4", "G-4", "C-5"):
        bar.place_notes(name, 4)
    p.play(bar, bpm=100, velocity=50)
    p.play("C-4")
    p.play("E", duration=10, velocity=40)
    
