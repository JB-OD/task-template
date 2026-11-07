Guess the number. Write one Python file that defines `guess(request)`. A scenario hides a whole number from 0 to 999 and lets your program guess at most 12 times. Each request is a dict:

- `feedback`: `"start"` for the first request, then `"higher"` if the hidden number is above your last guess and `"lower"` if it is below;
- `guess`: your last guess, or `None` at the start;
- `guesses`: how many you have made, and `limit`: the most you may make;
- `low` and `high`: the smallest and largest numbers still possible.

Answer with a whole number. A scenario ends when you guess the number or make the twelfth guess, and one you do not solve counts as 13 guesses. The score is the mean number of guesses over the hidden scenarios, and lower is better. A grade plays 100 hidden scenarios and shows totals only. A submitted program also plays 100 more, privately. A guess that is not a whole number from 0 to 999 voids the grade.

Your program may import `numpy` and the standard library.

The organiser's rules follow.
