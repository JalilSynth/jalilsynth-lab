# 12. A color that spreads

**The question in the video:** How do you find groups that aren't round?

**Algorithm:** DBSCAN · **Time:** 10 to 15 minutes · **Level:** beginner

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JalilSynth/jalilsynth-lab/blob/main/machine-learning/12-dbscan/activity.ipynb)

Video: coming soon on [JalilSynth](https://www.youtube.com/@JalilSynth).

## Steps

1. **Predict:** guess how k-means splits two moons.
2. **Run:** see it fail with 100 different starts.
3. **Change:** write who is near, spread the color and choose the reach.
4. **Check:** a cell tells you if each answer is right, with a hint if it isn't.

## Files

- `activity.ipynb`: the activity.
- `solution.ipynb`: the same notebook, solved and explained.
- `check.py`: the answer checks.

To run it on your computer: `pip install numpy matplotlib jupyter scikit-learn`, then open `activity.ipynb`.

## Source

The moons are generated in the notebook with scikit-learn's `make_moons`, plus ten loose dots placed by hand, so nothing is downloaded.
