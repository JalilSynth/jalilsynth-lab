# 10. Sixteen colors

**The question in the video:** Can you draw a photo of 96,615 colors with only 16?

**Algorithm:** k-means · **Time:** 10 to 15 minutes · **Level:** beginner

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JalilSynth/jalilsynth-lab/blob/main/machine-learning/10-k-means/activity.ipynb)

Video: coming soon on [JalilSynth](https://www.youtube.com/@JalilSynth).

## Steps

1. **Predict:** guess how good a photo looks with 16 colors.
2. **Run:** look at the pixels as dots in a space of color.
3. **Change:** write the two steps of k-means, then choose how many colors you need.
4. **Check:** a cell tells you if each answer is right, with a hint if it isn't.

## Files

- `activity.ipynb`: the activity.
- `solution.ipynb`: the same notebook, solved and explained.
- `check.py`: the answer checks.

To run it on your computer: `pip install numpy matplotlib jupyter scikit-learn`, then open `activity.ipynb`.

## Source

The photo comes with scikit-learn (`china.jpg`). Photo: danielbuechele, CC BY 2.0, https://www.flickr.com/photos/danielbuechele/6061409035. The notebook redraws it with fewer colors.
