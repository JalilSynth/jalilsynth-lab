# 21. The first word

**The question in the video:** Why do networks forget the start of a sentence?

**Algorithm:** recurrent network and LSTM · **Time:** 10 to 15 minutes · **Level:** beginner

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JalilSynth/jalilsynth-lab/blob/main/machine-learning/21-recurrent-network/activity.ipynb)

Video: coming soon on [JalilSynth](https://www.youtube.com/@JalilSynth).

## Steps

1. **Predict:** guess how much of the first word is left after 50.
2. **Run:** pass a memory from word to word.
3. **Change:** add gates that decide what to keep and what to write.
4. **Check:** a cell tells you if each answer is right, with a hint if it isn't.

## Files

- `activity.ipynb`: the activity.
- `solution.ipynb`: the same notebook, solved and explained.
- `check.py`: the answer checks.

To run it on your computer: `pip install numpy matplotlib jupyter`, then open `activity.ipynb`.

## Source

The sentences are random numbers generated in the notebook, so nothing is downloaded. The gates are set by hand to see what they do; an LSTM learns them (Hochreiter and Schmidhuber, 1997; the gate that keeps or forgets is from Gers, Schmidhuber and Cummins, 2000).
