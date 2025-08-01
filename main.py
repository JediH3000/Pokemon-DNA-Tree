from pokemon_utils import get_pokemon_data
from scoring import score_similarity_matrix
from generate_csv import export_to_csv
import pandas as pd

# Load Pokémon list
with open("data/pokemon_list.txt", "r") as f:
    names = [line.strip().lower() for line in f if line.strip()]

# Get data
pokemon_data = [get_pokemon_data(name) for name in names]

# Score matrix
df = score_similarity_matrix(pokemon_data)

# Export
export_to_csv(df, "data/matrix.csv")
print("Matrix exported to data/matrix.csv")