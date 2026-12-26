# 20. Two pixels

**The question in the video:** Why does a network go blind if you move the image two pixels?

**Algorithm:** convolutional network · **Time:** 10 to 15 minutes · **Level:** beginner

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JalilSynth/jalilsynth-lab/blob/main/machine-learning/20-convolutional-network/activity.ipynb)

Video: coming soon on [JalilSynth](https://www.youtube.com/@JalilSynth).

## Steps

1. **Predict:** guess what happens when the digits move two pixels.
2. **Run:** train a usual network and move the image.
3. **Change:** build the small window that looks for a stroke everywhere.
4. **Check:** a cell tells you if each answer is right, with a hint if it isn't.

## Files

- `activity.ipynb`: the activity.
- `solution.ipynb`: the same notebook, solved and explained.
- `check.py`: the answer checks.

To run it on your computer: `pip install numpy matplotlib jupyter scikit-learn`, then open `activity.ipynb`.

## Source

The digits come with scikit-learn: 1,797 handwritten digits of 8 by 8 pixels, from the UCI Optical Recognition of Handwritten Digits dataset.
