# 22. What is it?

**The question in the video:** How does a machine know what “it” means?

**Algorithm:** attention · **Time:** 10 to 15 minutes · **Level:** beginner

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JalilSynth/jalilsynth-lab/blob/main/machine-learning/22-attention/activity.ipynb)

Video: coming soon on [JalilSynth](https://www.youtube.com/@JalilSynth).

## Steps

1. **Predict:** guess what “it” means before and after changing one word.
2. **Run:** give each word a list of numbers.
3. **Change:** write the look, and let “it” take in another word.
4. **Check:** a cell tells you if each answer is right, with a hint if it isn't.

## Files

- `activity.ipynb`: the activity.
- `solution.ipynb`: the same notebook, solved and explained.
- `check.py`: the answer checks.

To run it on your computer: `pip install numpy matplotlib jupyter`, then open `activity.ipynb`.

## Source

The sentence is a classic test of common sense, from the Winograd Schema Challenge (Levesque, Davis and Morgenstern, 2012). The numbers for each word are set by hand to see what attention does with them; a real model learns them. Attention in this form is from Vaswani et al., “Attention Is All You Need” (2017).
