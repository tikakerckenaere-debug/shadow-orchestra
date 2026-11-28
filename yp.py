import os
import time
import fluidsynth

synth = fluidsynth.Synth()
synth.start()

soundfont_id = synth.sfload("your_piano.sf2")
synth.program_select(0, soundfont_id, 0, 0)

# Find the folder containing this Python file
dll_folder = os.path.dirname(os.path.abspath(__file__))

# Make FluidSynth discoverable on Windows
os.environ["PATH"] = dll_folder + os.pathsep + os.environ["PATH"]

# Register the folder for Windows DLL loading
_dll_handle = os.add_dll_directory(dll_folder)

from pypiano import Instrument, Piano
from mingus.containers import Bar, Note, NoteContainer

print("FluidSynth connected!")


with Piano() as p:
    # Play a simple C-4 via audio; play() returns when the note has sounded for a second
    #note = ("C-4")
    #p.play(note, duration=2, velocity=80)
    #p.play("C-4")
    #bar = Bar()
    #for name in ("C-4", "E-4", "G-4", "C-5"):
    #    bar.place_notes(name, 4)
    #p.play(bar, bpm=100, velocity=50)
    #p.play("C-4")
    #p.play("E", duration= 10, velocity=40)
    BASE_NOTE = 36

    def zone_to_midi (zone):
        return BASE_NOTE + zone

    p.play(zone_to_midi (0))
    p.play(zone_to_midi (1))
    p.play(zone_to_midi (50))

    chord = NoteContainer( ["C-4","E-4","G-4"])
    p.play(chord, duration= 2, velocity=102)
    chord = NoteContainer( ["C","D","F"])
    p.play(chord, duration= 2, velocity=90)
    chord = NoteContainer( ["G","F","G-4"])
    p.play(chord, duration= 8, velocity=40)

    synth.noteon(0, 60, 80)
    synth.noteon(0, 54, 82)
    synth.noteon(0, 70, 90)

    time.sleep(2)

    synth.noteoff(0, 60)
