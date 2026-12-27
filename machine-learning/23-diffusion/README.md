# 23. Pure noise

**The question in the video:** How does an image come out of pure noise?

**Algorithm:** diffusion · **Time:** 10 to 15 minutes · **Level:** beginner

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JalilSynth/jalilsynth-lab/blob/main/machine-learning/23-diffusion/activity.ipynb)

Video: coming soon on [JalilSynth](https://www.youtube.com/@JalilSynth).

## Steps

1. **Predict:** guess what comes out of cleaning pure noise in a single step.
2. **Run:** bury a digit in noise until it disappears.
3. **Change:** clean the noise little by little, and get a digit.
4. **Check:** a cell tells you if each answer is right, with a hint if it isn't.

## Files

- `activity.ipynb`: the activity.
- `solution.ipynb`: the same notebook, solved and explained.
- `check.py`: the answer checks.

To run it on your computer: `pip install numpy matplotlib jupyter scikit-learn`, then open `activity.ipynb`.

## Source

The digits come with scikit-learn: 1,797 handwritten digits of 8 by 8 pixels, from the UCI Optical Recognition of Handwritten Digits dataset. The guess is calculated exactly from those digits; a real generator uses a neural network that learns to approximate it.
