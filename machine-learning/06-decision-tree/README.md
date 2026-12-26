# 06. Twenty questions

**The question in the video:** How can a hundred percent on the practice test be a problem?

**Algorithm:** decision tree · **Time:** 10 to 15 minutes · **Level:** beginner

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JalilSynth/jalilsynth-lab/blob/main/machine-learning/06-decision-tree/activity.ipynb)

Video: coming soon on [JalilSynth](https://www.youtube.com/@JalilSynth).

## Steps

1. **Predict:** guess how a perfect tree does with new dots.
2. **Run:** let a tree cut until every dot has its box.
3. **Change:** write the score that chooses each cut, then prune the tree.
4. **Check:** a cell tells you if each answer is right, with a hint if it isn't.

## Files

- `activity.ipynb`: the activity.
- `solution.ipynb`: the same notebook, solved and explained.
- `check.py`: the answer checks.

To run it on your computer: `pip install numpy matplotlib jupyter scikit-learn`, then open `activity.ipynb`.

## Source

The dots are generated in the notebook with scikit-learn's `make_moons`, so nothing is downloaded.
