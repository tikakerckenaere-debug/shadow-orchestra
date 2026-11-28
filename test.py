import os

folder = r"C:\Users\Tika Kerckenaere\OneDrive\Hacker club\shadow orchestra\fluidsynth-v2.6.2-win10-x64-cpp11 (1)\fluidsynth-v2.6.2-win10-x64-cpp11\bin"


os.environ["PATH"] = folder + os.pathsep + os.environ["PATH"]
os.add_dll_directory(folder)

import fluidsynth

print("FluidSynth connected!")