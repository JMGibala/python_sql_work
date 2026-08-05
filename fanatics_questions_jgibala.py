# IMPORTS
import pandas as pd
pd.set_option('display.max_rows', 500)
pd.set_option('display.max_columns', 500)
pd.set_option('display.width', 1000)
import numpy as np
from datetime import datetime, date


# HELPER FUNCTIONS
def get_top_players():
    return [
        {"name": "Rafael Devers", "team": "Boston Red Sox", "position": "third_base", "birthday": "October 24, 1996", "rank": 20},
        {"name": "Francisco Lindor", "team": "New York Mets", "position": "shortstop", "birthday": "November 14, 1993", "rank": 17},
        {"name": "Manny Machado", "team": "San Diego Padres", "position": "third_base", "birthday": "July 6, 1992", "rank": 4},
        {"name": "Ronald Acuña Jr.", "team": "Atlanta Braves", "position": "right_field", "birthday": "December 18, 1997", "rank": 14},
        {"name": "Gerrit Cole", "team": "New York Yankees", "position": "pitcher", "birthday": "September 8, 1990", "rank": 19},
        {"name": "Vladimir Guerrero Jr.", "team": "Toronto Blue Jays", "position": "first_base", "birthday": "March 16, 1999", "rank": 16},
        {"name": "Trea Turner", "team": "Philadelphia Phillies", "position": "shortstop", "birthday": "June 30, 1993", "rank": 8},
        {"name": "Austin Riley", "team": "Atlanta Braves", "position": "third_base", "birthday": "April 2, 1997", "rank": 18},
        {"name": "Freddie Freeman", "team": "Los Angeles Dodgers", "position": "first_base", "birthday": "September 12, 1989", "rank": 5},
        {"name": "Nolan Arenado", "team": "St. Louis Cardinals", "position": "third_base", "birthday": "April 16, 1991", "rank": 10},
        {"name": "Julio Rodriguez", "team": "Seattle Mariners", "position": "center_field", "birthday": "December 29, 2000", "rank": 7},
        {"name": "Sandy Alcantara", "team": "Miami Marlins", "position": "pitcher", "birthday": "September 7, 1995", "rank": 11},
        {"name": "Aaron Judge", "team": "New York Yankees", "position": "right_field", "birthday": "April 26, 1992", "rank": 3},
        {"name": "Shohei Ohtani", "team": "Los Angeles Angels", "position": "pitcher", "birthday": "July 5, 1994", "rank": 1},
        {"name": "Mookie Betts", "team": "Los Angeles Dodgers", "position": "right_field", "birthday": "October 7, 1992", "rank": 9},
        {"name": "Yordan Alvarez", "team": "Houston Astros", "position": "left_field", "birthday": "June 27, 1997", "rank": 15},
        {"name": "Jose Ramirez", "team": "Cleveland Guardians", "position": "third_base", "birthday": "September 17, 1992", "rank": 13},
        {"name": "Paul Goldschmidt", "team": "St. Louis Cardinals", "position": "first_base", "birthday": "September 10, 1987", "rank": 12},
        {"name": "Juan Soto", "team": "San Diego Padres", "position": "right_field", "birthday": "October 25, 1998", "rank": 6},
        {"name": "Mike Trout", "team": "Los Angeles Angels", "position": "center_field", "birthday": "August 7, 1991", "rank": 2}
    ]


def get_signed_card_data():
    return [
        {"player_name": "Francisco Lindor", "quantity": 1},
        {"player_name": "Mookie Betts", "quantity": 300},
        {"player_name": "Austin Riley", "quantity": 600},
        {"player_name": "Jose Ramirez", "quantity": 75},
        {"player_name": "Julio Rodriguez", "quantity": 1000},
        {"player_name": "Shohei Ohtani", "quantity": 15},
        {"player_name": "Trea Turner", "quantity": 250},
        {"player_name": "Aaron Judge", "quantity": 500},
        {"player_name": "Paul Goldschmidt", "quantity": 10},
        {"player_name": "Vladimir Guerrero Jr.", "quantity": 500},
    ]


def calculate_age(birthday_str):
    """
    Shared helper used by Q2 and Q4.
    Converts a birthday string like 'October 24, 1996' into a whole-number
    age in years, based on today's date.
    """
    # Parse the "Month Day, Year" string into a real date object
    birth_date = datetime.strptime(birthday_str, "%B %d, %Y").date()
    today = date.today()
    # Start with the plain difference in calendar years
    age = today.year - birth_date.year
    # If this year's birthday hasn't happened yet, the person is one year younger than that
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1
    return age


# Interview Code
print("Hello Fanatics!") #left it in because it's cute <3

# Question 1 
# Get the list of players and, for each player, print their name and rank, sorted by rank ascending.

def q1():
    print("-----------QUESTION 1-----------")
    # Step 1: Load the list of player dicts into a DataFrame so it's easy to sort/select columns
    df = pd.DataFrame(get_top_players())
    # Step 2: Sort by rank ascending (rank 1 = the top-ranked player)
    df_sorted = df.sort_values(by="rank", ascending=True)
    # Step 3: Keep only the two columns the question asks for
    result = df_sorted[["name", "rank"]]
    # Step 4: Print without the pandas row index, just name + rank
    print(result.to_string(index=False))
    print("---------END QUESTION 1---------\n")

q1()

# Question 2
# Copy the code from Q1 and include the player's age. Sort by age descending

def q2():
    print("-----------QUESTION 2-----------")
    # Step 1: Load players into a DataFrame
    df = pd.DataFrame(get_top_players())
    # Step 2: Derive an "age" column from each player's birthday string using the shared helper
    df["age"] = df["birthday"].apply(calculate_age)
    # Step 3: Sort by age descending (oldest player first), per the question
    df_sorted = df.sort_values(by="age", ascending=False)
    # Step 4: Print name, rank, and age
    result = df_sorted[["name", "rank", "age"]]
    print(result.to_string(index=False))
    print("---------END QUESTION 2---------\n")

q2()


# Question 3
# Print the list of players who we don't have signed cards for

def q3():
    print("-----------QUESTION 3-----------")
    # Step 1: Build a DataFrame of all top players
    players_df = pd.DataFrame(get_top_players())
    # Step 2: Build a DataFrame of signed-card records
    signed_df = pd.DataFrame(get_signed_card_data())
    # Step 3: Collect the unique set of player names that already have at least one signed card
    signed_names = set(signed_df["player_name"].unique())
    # Step 4: Filter the players list down to names that are NOT in the signed set
    unsigned_df = players_df[~players_df["name"].isin(signed_names)]
    # Step 5: Print the players we don't have signed cards for
    print(unsigned_df["name"].to_string(index=False))
    print("---------END QUESTION 3---------\n")

q3()

# Question 4
# Our athlete relations team wants to sign on 3 new players. The team has provided us with a formula for determining the price of a signed baseball card:
# `(21 - rank) * 1000 / (age - 20)`
# Which 3 players should they reach out to in order to get the highest value cards?

def q4():
    print("-----------QUESTION 4-----------")
    # Step 1: Build a DataFrame of all players and compute age, since the pricing
    # formula depends on it
    players_df = pd.DataFrame(get_top_players())
    players_df["age"] = players_df["birthday"].apply(calculate_age)

    # Step 2: The team wants to sign NEW players -- i.e. players we don't already
    # have signed cards for. Reuse the same filter logic as Q3 to build that pool.
    signed_df = pd.DataFrame(get_signed_card_data())
    signed_names = set(signed_df["player_name"].unique())
    candidates = players_df[~players_df["name"].isin(signed_names)].copy()

    # Step 3: Apply the athlete relations pricing formula: (21 - rank) * 1000 / (age - 20)
    candidates["card_value"] = (21 - candidates["rank"]) * 1000 / (candidates["age"] - 20)

    # Step 4: Sort candidates by card_value descending and take the top 3
    top_3 = candidates.sort_values(by="card_value", ascending=False).head(3)

    # Step 5: Print the recommended players along with the inputs and computed value
    print(top_3[["name", "rank", "age", "card_value"]].to_string(index=False))
    print("---------END QUESTION 4---------\n")

q4()