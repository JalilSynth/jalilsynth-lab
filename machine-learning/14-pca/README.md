# 14. The best shadow

**The question in the video:** How many of the 64 numbers in an image do you really need?

**Algorithm:** PCA (principal component analysis) · **Time:** 10 to 15 minutes · **Level:** beginner

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JalilSynth/jalilsynth-lab/blob/main/machine-learning/14-pca/activity.ipynb)

Video: coming soon on [JalilSynth](https://www.youtube.com/@JalilSynth).

## Steps

1. **Predict:** guess how many numbers keep 90% of the differences.
2. **Run:** look at the shadow of a cloud of flowers from two sides.
3. **Change:** measure what each direction keeps and rebuild the digits.
4. **Check:** a cell tells you if each answer is right, with a hint if it isn't.

## Files

- `activity.ipynb`: the activity.
- `solution.ipynb`: the same notebook, solved and explained.
- `check.py`: the answer checks.

To run it on your computer: `pip install numpy matplotlib jupyter scikit-learn`, then open `activity.ipynb`.

## Source

The flowers (Iris: Fisher, 1936; collected by Anderson) and the 1,797 digits of 8 by 8 pixels (UCI Optical Recognition of Handwritten Digits) come with scikit-learn.
