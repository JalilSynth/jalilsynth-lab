# 01. Tracks or wheels

**The question:** why does a robot on tracks sink less than the same robot on wheels?

**Topic:** pressure and elastic energy · **Time:** 10 to 15 minutes, plus a small experiment with sand · **Level:** beginner

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JalilSynth/jalilsynth-lab/blob/main/robotics/01-tracked-robot/activity.ipynb)

![A small green robot on black tracks, with two arms and a smiling face](images/robot.jpg)

*Computer render. The robot hasn't been printed yet.*

## Steps

1. **Predict:** guess which one sinks deeper on sand, and by how much.
2. **Run:** calculate how deep four wheels go.
3. **Change:** write the pressure formula and find how deep the tracks go.
4. **Check:** compare your answers, then measure it with a tray of sand.

## Build the robot

You can do the notebook without it. If you have a 3D printer, [BUILD.md](BUILD.md) has the parts, the shopping list and the steps ([en español](BUILD.es.md)). It runs on a rubber band, with no motors and no batteries.

## Files

- `activity.ipynb`: the activity.
- `solution.ipynb`: the same notebook, solved and explained.
- `check.py`: the answer checks.
- `BUILD.md`, `BUILD.es.md`: how to print it and put it together.
- `PROMPTS.md`: the instructions for Claude, so you can repeat it or make your own.
- `print/`: STL, 3MF and STEP files.
- `source/`: the original 3D Builds files.

To run the notebook on your computer: `pip install matplotlib jupyter`, then open `activity.ipynb`.

## What was checked, and what wasn't

Everything was checked on a computer only: the parts don't overlap, the tracks go around without catching, and a simplified physics simulation drives about 580 mm on 4 turns of the band. **It hasn't been printed or put together.** The pull of the rubber band is a calculation, not a measurement. Ask someone with experience to check the design before you use it.
