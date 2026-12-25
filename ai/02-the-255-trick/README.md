# 02. The 255 trick

**The question in the video:** if a machine proves that code keeps its promise, is the code right?

**Topic:** contracts and formal verification · **Time:** 10 to 15 minutes · **Level:** beginner

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JalilSynth/jalilsynth-lab/blob/main/ai/02-the-255-trick/activity.ipynb)

Video: coming soon on [JalilSynth](https://www.youtube.com/@JalilSynth).

## Steps

1. **Predict:** read a contract and guess whether it can be fooled.
2. **Run:** try useless code against it, on every possible input.
3. **Change:** write a contract that only the right answer can keep. Then do it again for sorting.
4. **Check:** a cell tells you if each answer is right, with a hint if it isn't.

## Files

- `activity.ipynb`: the activity.
- `solution.ipynb`: the same notebook, solved and explained.
- `check.py`: the answer checks.

It only needs Python. To run it on your computer: `pip install jupyter`, then open `activity.ipynb`.

## Source

The idea of contracts comes from [Rattle](https://github.com/anthropics/rattle), an experimental language published by Anthropic in December 2026. The notebook uses plain Python, not Rattle, and the 255 example is ours. Rattle's [threat model](https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md) explains why its contracts still need a human review.
