# 05. One polite word

**The question in the video:** How can the word "thanks" break a spam filter?

**Algorithm:** Naive Bayes · **Time:** 10 to 15 minutes · **Level:** beginner

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JalilSynth/jalilsynth-lab/blob/main/machine-learning/05-naive-bayes/activity.ipynb)

Video: coming soon on [JalilSynth](https://www.youtube.com/@JalilSynth).

## Steps

1. **Predict:** guess what one extra word does to the filter.
2. **Run:** count the words and multiply the clues.
3. **Change:** fix the filter by adding one.
4. **Check:** a cell tells you if each answer is right, with a hint if it isn't.

## Files

- `activity.ipynb`: the activity.
- `solution.ipynb`: the same notebook, solved and explained.
- `check.py`: the answer checks.

To run it on your computer: `pip install numpy matplotlib jupyter`, then open `activity.ipynb`.

## Source

The 20 messages are made up for this activity, so the counts are small and you can check them by hand. The filter only looks at the words that are in the message, which is a simple version of Naive Bayes.
