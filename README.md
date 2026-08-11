# Jeopardy! Daily Double Analysis

## Overview

This project analyzes over 500,000 Jeopardy! clues to investigate how Daily Doubles are distributed across the game board.

Questions explored include:

- Which rows and columns most commonly contain Daily Doubles?
- How does placement differ between Jeopardy and Double Jeopardy?
- Are Daily Doubles randomly distributed?

## Dataset

- Source: J! Archive
- 500,000+ clues
- 8,660 complete games analyzed

## Main findings

- Daily Doubles are concentrated in the bottom three rows of the board.
- Row 4 contains the highest proportion of Daily Doubles.
- Double Jeopardy shifts Daily Doubles upward relative to the Jeopardy round.
- Column 6 becomes relatively more common during Double Jeopardy.

## Notebook

See:
notebooks/DailyDoubles.ipynb

## Technologies

- Python
- pandas
- matplotlib
- seaborn