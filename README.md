Vice City Player Stats Analyzer

A Python script built with pandas to analyze player combat performance, assign skill ranks, predict future kills based on practice hours, and compare city-level averages.

Features

• Performance Metrics: Calculates each player's Kill/Death (KD_Ratio) and average kills per match (Avg_Kills).
• Automated Skill Ranking: Categorizes players into Pro (30+ kills), Average (20–29 kills), or Noob (<20 kills).
• Practice Prediction: Estimates expected kills per hour of practice and projects total kills for 6 hours of training.
• City Comparison: Groups player data by location (Miami vs. Vice City) to determine which city has the higher average kill count.

Prerequisites

• Python 3.x
• pandas library

Installation

1. Install the required dependency using pip:bash
pip install pandas
Use code with caution.
2. Save the script as player_stats.py and run it:bash
python player_stats.py
Use code with caution.

Sample Output

• KD/Avg Kills: Displays the full DataFrame with calculated KD_Ratio and Avg_Kills columns.
• Rank: Outputs a summary table of Name, Kills, and assigned Rank.
• Prediction: Prints the calculated kill rate (7.33 kills/hour) and 6-hour projection (44.0 kills).
• Winner City: Shows Miami leading with 30.5 average kills compared to Vice City at 16.33.
