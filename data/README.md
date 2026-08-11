# Data

This project uses data from the J! Archive, a fan-maintained archive of *Jeopardy!* clues. Jwolle1 compiled a data set through Season 41 that was used in this project.

## Directory structure

```
data/
├── raw/
└── processed/
    └── clean_big_jeopardy.csv
    └── daily_doubles.csv
```

## Processed data

`clean_big_jeopardy.csv` is a cleaned version of the original dataset used throughout this project. Cleaning steps include:

- converting air dates to datetime format
- converting clue values to numeric values
- standardizing question and answer text
- calculating question and answer lengths
- identifying Daily Doubles
- reconstructing board row and column positions when possible

Once the row and column information was added, it was saved as daily_doubles.csv.

The processed datasets (`clean_big_jeopardy.csv` and
`daily_doubles.csv`) are not included in this repository because they
exceed GitHub's file size limits.

Run

python src/build_clean_dataset.py

to generate them after obtaining the raw dataset from Jwolle1's GitHub. 

## Source

Original data:
- J! Archive: https://j-archive.com/
- Jwolle1's GitHub https://github.com/jwolle1/jeopardy_clue_dataset/releases/tag/v41
