import csv
import statistics
import matplotlib.pyplot as plt

def read_csv(filename='dataset.csv'):
    """
    Reads a CSV file and displays its contents.
    """
    try:
        with open(filename, 'r', newline='', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile)
            
            # Read header
            header = next(reader)
            print(f"Columns: {', '.join(header)}\n")
            
            # Read and display data rows
            for row in reader:
                print(', '.join(row))
            
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except Exception as e:
        print(f"Error reading file: {e}")


def calculate_statistics(filename='dataset.csv'):
    """
    Reads a CSV file and calculates statistics for each numeric column.
    """
    try:
        with open(filename, 'r', newline='', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile)
            
            # Read header
            header = next(reader)
            num_columns = len(header)
            
            # Initialize lists to store values for each column
            columns = [[] for _ in range(num_columns)]
            
            # Read data and store in columns
            for row in reader:
                for i, value in enumerate(row):
                    try:
                        columns[i].append(float(value))
                    except ValueError:
                        print(f"Warning: Skipping non-numeric value '{value}' in column '{header[i]}'")
            
            # Calculate and display statistics for each column
            print("\n" + "=" * 50)
            print("Statistics:")
            print("=" * 50)
            
            for i, col_name in enumerate(header):
                if columns[i]:  # Check if column has data
                    mean_val = statistics.mean(columns[i])
                    median_val = statistics.median(columns[i])
                    stdev_val = statistics.stdev(columns[i]) if len(columns[i]) > 1 else 0
                    
                    print(f"\nColumn: {col_name}")
                    print(f"  Mean: {mean_val:.2f}")
                    print(f"  Median: {median_val:.2f}")
                    print(f"  Standard Deviation: {stdev_val:.2f}")
                else:
                    print(f"\nColumn: {col_name} - No numeric data")
            
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except Exception as e:
        print(f"Error reading file: {e}")


def plot_scatter(filename='dataset.csv'):
    """
    Reads a CSV file and creates a scatter plot of column 1 vs column 2.
    """
    try:
        with open(filename, 'r', newline='', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile)
            
            # Read header
            header = next(reader)
            
            if len(header) < 2:
                print("Error: CSV file must have at least 2 columns for scatter plot.")
                return
            
            # Initialize lists for the two columns
            col1 = []
            col2 = []
            
            # Read data and store in columns
            for row in reader:
                if len(row) >= 2:
                    try:
                        col1.append(float(row[0]))
                        col2.append(float(row[1]))
                    except ValueError:
                        print(f"Warning: Skipping non-numeric value in row")
            
            if not col1 or not col2:
                print("Error: No valid numeric data found for plotting.")
                return
            
            # Create scatter plot
            plt.figure(figsize=(8, 6))
            plt.scatter(col1, col2, alpha=0.6, s=50)
            plt.xlabel(header[0])
            plt.ylabel(header[1])
            plt.title(f'Scatter Plot: {header[0]} vs {header[1]}')
            plt.grid(True, alpha=0.3)
            plt.tight_layout()
            plt.show()
            
            print(f"\nScatter plot displayed: {header[0]} vs {header[1]}")
            
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except ImportError:
        print("Error: matplotlib is not installed. Install it with: pip install matplotlib")
    except Exception as e:
        print(f"Error creating plot: {e}")


if __name__ == "__main__":
    read_csv()
    calculate_statistics()
    plot_scatter()
