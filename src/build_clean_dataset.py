# This is to clean the large Jeopardy dataset.

import pandas as pd
import re
import numpy as np

def clean_dates(df):
    '''
    Converts the air date into a datetime object
    Extracts Year, Month, Day, and Decade
    '''
    df["air_date"]= pd.to_datetime(df["air_date"])
    df['Year'] = df["air_date"].dt.year
    df["Month"] = df["air_date"].dt.month
    df["Day"] = df["air_date"].dt.day
    df["Decade"] = 10*(df["Year"]//10)
    return df

def clean_question(df):
    '''
    Removes leading "the" and "a" from questions when not part of titles.
    '''
    def normalize_question(text):
        if pd.isna(text) or text is None:
            return ""
        if text.startswith("a "):
            return text[2:].strip()
        elif text.startswith("the "):
            return text[4:].strip()
        else:
            return text
    
    df['clean_question'] = df['question'].apply(normalize_question)
    return df

def clean_text(df):
    ''' 
        Strips away punctuation, turns the clues/answers into lower case, and standardizes spacing.
        Replaces weird/blank values with "".
    '''
    def normalize_text(text):
        if pd.isna(text) or text is None:
            return ""
        
        text = text.lower()
        PUNCT_RE = re.compile(r"[^A-Za-z0-9\s]")
        SPACE_RE = re.compile(r"\s+")
        text = PUNCT_RE.sub("", text)
        text = SPACE_RE.sub(" ", text).strip()

        return text

    df["clean_question"] = df["clean_question"].apply(normalize_text)
    df["clean_answer"] = df["answer"].apply(normalize_text)

    return df

def add_derived_columns(df):
    '''
    Creates columns for the lengths of questions and answers.
    Creates columns for the number of words in questions and answers.
    Creates a column for whether or not a clue is a daily double.
    Creates a column for whether a clue was in a tournament.
    '''
    def length(s):
        return sum(len(word) for word in s.split())
    def num_words(s):
        return len(s.split())
    df['question_length'] = df["clean_question"].apply(length)
    df['answer_length'] = df['clean_answer'].apply(length)
    df['question_words'] = df['clean_question'].apply(num_words)
    df['answer_words'] = df['clean_answer'].apply(num_words)
    df['is_daily_double'] = df['daily_double_value'] != 0
    df["is_tournament"] = df["notes"].notna()
    return df

def clean_answer_slot(df):
    """
    Adds the board-row position of each clue.

    Final Jeopardy is assigned slot 0.
    Regular clues are assigned slots 1 through 5.
    """
    change_date = pd.Timestamp("2001-11-26")
    before_change = df["air_date"] < change_date

    conditions = [
        df["round"].eq(3),
        before_change & df["round"].eq(1),
        before_change & df["round"].eq(2),
        ~before_change & df["round"].eq(1),
        ~before_change & df["round"].eq(2),
    ]

    choices = [
        0,
        df["clue_value"] // 100,
        df["clue_value"] // 200,
        df["clue_value"] // 200,
        df["clue_value"] // 400,
    ]

    df["answer_slot"] = pd.Series(
        np.select(conditions, choices, default=np.nan),
        index=df.index,
    ).astype("Int64")

    return df


def clean_dataset():
    df = pd.read_csv("../data/jeopardy_dataset_seasons_1-41/combined_season1-41.tsv", sep='\t')
    df = clean_dates(df)
    df = clean_question(df)
    df = clean_text(df)
    df = add_derived_columns(df)
    df = clean_answer_slot(df)
    return df

if __name__ == "__main__":
    df = clean_dataset()
    print(df.info())
    print(df.head())
    df.to_csv("../data/processed/clean_big_jeopardy.csv", index = False)