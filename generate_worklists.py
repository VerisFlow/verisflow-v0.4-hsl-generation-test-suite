import os
import csv
import random

# --- Configuration ---
# The number of files you want to generate
NUM_FILES = 100
# The name of the folder where files will be saved
OUTPUT_FOLDER = "generated_worklists"
# The list of allowed labware IDs to choose from
ALLOWED_PLATES = [f"Plate_{i}" for i in range(1, 11)]
# -----------------

def get_source_positions(count):
    """Generates a list of well positions from the source half of the plate (cols 1-6)."""
    positions = []
    rows = [chr(ord('A') + i) for i in range(8)]  # A to H
    source_cols = range(1, 7)  # Columns 1 to 6
    for col in source_cols:
        for row in rows:
            positions.append(f"{row}{col}")
    
    # Shuffle the positions to get random wells for each file
    random.shuffle(positions)
    return positions[:count]

def create_worklist_file(filename):
    """Creates a single CSV worklist file based on a template."""
    
    # --- Randomized Parameters ---
    # Randomly select two UNIQUE plates from the allowed list for source and destination
    s_plate_id, t_plate_id = random.sample(ALLOWED_PLATES, 2)
    
    # Randomize the volume start and step increment
    start_volume = round(random.uniform(5.0, 50.0), 2)
    volume_step = round(random.uniform(0.5, 5.0), 2)
    
    # Randomize the number of transfers (rows) for this file
    num_rows = random.randint(24, 48) # Max is 48 for a half-plate

    # Get a random list of unique source positions
    source_positions = get_source_positions(num_rows)
    
    with open(filename, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        
        # Write the header row
        writer.writerow(['SLabwareId', 'SPositionId', 'TLabwareId', 'TPositionId', 'Volume'])
        
        current_volume = start_volume
        
        for s_pos in source_positions:
            s_row = s_pos[0]
            s_col = int(s_pos[1:])
            
            # Calculate the target position by adding 6 to the source column.
            # This ensures sources (cols 1-6) map to targets (cols 7-12).
            t_col = s_col + 6
            t_pos = f"{s_row}{t_col}"
            
            # Write the data row
            writer.writerow([s_plate_id, s_pos, t_plate_id, t_pos, f"{current_volume:.2f}"])
            
            # Increment the volume for the next transfer
            current_volume += volume_step

def main():
    """Main function to create the directory and generate all files."""
    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)
        print(f"Created directory: {OUTPUT_FOLDER}")

    for i in range(1, NUM_FILES + 1):
        # File naming format: test_worklist_001.csv, test_worklist_002.csv, etc.
        filename = os.path.join(OUTPUT_FOLDER, f"test_worklist_{i:03d}.csv")
        create_worklist_file(filename)
        print(f"Generated file: {filename}")
        
    print(f"\nSuccess! All {NUM_FILES} files have been generated in the '{OUTPUT_FOLDER}' directory.")

if __name__ == "__main__":
    main()