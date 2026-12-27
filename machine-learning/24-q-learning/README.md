# 24. The cliff

**The question in the video:** How do you learn a path if nobody tells you the rules?

**Algorithm:** Q-learning · **Time:** 10 to 15 minutes · **Level:** beginner

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JalilSynth/jalilsynth-lab/blob/main/machine-learning/24-q-learning/activity.ipynb)

Video: coming soon on [JalilSynth](https://www.youtube.com/@JalilSynth).

## Steps

1. **Predict:** guess how many times the robot falls before it learns.
2. **Run:** let it walk without knowing anything.
3. **Change:** write how it learns from each step.
4. **Check:** a cell tells you if each answer is right, with a hint if it isn't.

## Files

- `activity.ipynb`: the activity.
- `solution.ipynb`: the same notebook, solved and explained.
- `check.py`: the answer checks.

To run it on your computer: `pip install numpy matplotlib jupyter`, then open `activity.ipynb`.

## Source

The cliff is a classic example from Sutton and Barto, *Reinforcement Learning: An Introduction*. It's a grid of 4 by 12 squares made in the notebook, so nothing is downloaded. Q-learning is from Watkins (1989).
