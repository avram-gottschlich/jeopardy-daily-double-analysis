# Jeopardy! Daily Double Analysis

## Project Overview

This project analyzes over 500,000 Jeopardy! clues spanning from September 1984 to July 2025 to investigate how Daily Doubles are distributed across the game board.

The analysis investigates three primary questions:

- Are Daily Doubles more likely to appear in certain board positions?
- How does placement differ between the Jeopardy and Double Jeopardy rounds?
- How has the distribution of Daily Doubles changed over time?

## Dataset

- Source: J! Archive
- 529,939 clues
- 8,660 games analyzed with all thirteen categories placed

See the [data documentation](data/README.md) for dataset sources and preparation instructions.

## Key findings

- **Row Placement:** Approximately 37.5% of Daily Doubles appear in the fourth row, making it the most common row overall.
- **Column Placement:** Approximately 6.0% of recorded clues in the first column are Daily Doubles, compared with 3.5% in the sixth column, among games with reconstructed board positions.
- **Differences between rounds:** Daily Doubles are relatively more likely to appear higher on the board in Double Jeopardy, particularly in the second and third rows.
- **Historical changes:** From 2004–2008, column 2 contained only 6.7% of Daily Doubles in Jeopardy and 7.7% in Double Jeopardy, compared with a uniform-distribution benchmark of 16.67%.
- **Relationship between rounds:** Annual proportions of Daily Doubles in column 2 have a Pearson correlation coefficient of approximately 0.67 between the two rounds.

## Methodology

The analysis involved:

1. Cleaning and transforming the original clue-level dataset.
2. Reconstructing board positions using clue values, air dates, rounds, and category ordering.
3. Validating reconstructed column positions against five randomly selected games from J! Archive.
4. Calculating Daily Double frequencies and conditional probabilities by board position.
5. Comparing distributions between rounds while accounting for the additional Daily Double in the second round.
6. Assessing historical data coverage and potential sources of bias.
7. Investigating changes in placement using five-year intervals and annual distributions.

Board positions were reconstructed for 8,660 games with all thirteen categories represented.

## Visualizations

The analysis uses heatmaps to illustrate board-position probabilities and line charts to investigate historical trends.

### Overall Daily Double Placement

![Overall Daily Double probability heatmap](figures/daily_double_probability.png)

Daily Doubles are concentrated in the bottom three rows of the board, with noticeable differences between columns.

### Historical Changes in Column 2

![Historical column 2 distribution by round](figures/column_2_over_time.png)

The decline in Daily Double placement in column 2 during the 2000s occurred in both rounds, suggesting that the pattern was not specific to either round. The underlying cause cannot be determined from the available data.

## Notebook

[View the full analysis](notebooks/DailyDoubles.ipynb)

## Technologies

- Python
- pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook
- Git and GitHub

## Running the Analysis

1. Clone or download this repository.
2. Install the required Python packages:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Obtain the original dataset and follow the preparation instructions in [data/README.md](data/README.md).
4. Open `notebooks/DailyDoubles.ipynb` in Jupyter and run all cells.

## Limitations

Historical data coverage varies, particularly during the earlier years of the show. Some games lack sufficient information to reconstruct board positions, and not every Daily Double is revealed during gameplay. These limitations may introduce selection bias.

The analysis is descriptive and does not establish the causes of changes in Daily Double placement.

## Potential Extensions

- Investigating which categories are more likely to contain Daily Doubles.
- Analyzing changes in contestant wagering strategies.
- Incorporating additional seasons of data.