import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Global variables
df = None
current_plot = None

# -------------------------------
# 1. Load Dataset
# -------------------------------
def load_dataset():
    global df
    path = input("Enter the path of the dataset (CSV file): ")
    try:
        df = pd.read_csv(path)
        print("Dataset loaded successfully!")
    except Exception as e:
        print("Error loading dataset:", e)

# -------------------------------
# 2. Explore Data
# -------------------------------
def explore_data():
    if df is None:
        print("Please load dataset first!")
        return
    
    print("\n# Explore Data")
    print("1. Display first 5 rows")
    print("2. Display last 5 rows")
    print("3. Display column names")
    print("4. Display data types")
    print("5. Display basic info")
    
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        print(df.head())
    elif choice == 2:
        print(df.tail())
    elif choice == 3:
        print(df.columns)
    elif choice == 4:
        print(df.dtypes)
    elif choice == 5:
        print(df.info())

# -------------------------------
# 3. DataFrame Operations
# -------------------------------
def dataframe_operations():
    if df is None:
        print("Load dataset first!")
        return
    
    print("\n# DataFrame Operations")
    print("1. Filter data")
    print("2. Sort data")
    print("3. Group data")
    
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        col = input("Enter column name: ")
        val = input("Enter value to filter: ")
        print(df[df[col] == val])
    
    elif choice == 2:
        col = input("Enter column name to sort: ")
        print(df.sort_values(by=col))
    
    elif choice == 3:
        col = input("Enter column name to group by: ")
        print(df.groupby(col).mean(numeric_only=True))

# -------------------------------
# 4. Handle Missing Data
# -------------------------------
def handle_missing_data():
    global df
    if df is None:
        print("Load dataset first!")
        return
    
    print("\n# Handle Missing Data")
    print("1. Display rows with missing values")
    print("2. Fill missing values with mean")
    print("3. Drop rows with missing values")
    print("4. Replace missing values with specific value")
    
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        missing = df[df.isnull().any(axis=1)]
        if missing.empty:
            print("No missing values found!")
        else:
            print(missing)
    
    elif choice == 2:
        df.fillna(df.mean(numeric_only=True), inplace=True)
        print("Missing values filled with mean.")
    
    elif choice == 3:
        df.dropna(inplace=True)
        print("Rows with missing values dropped.")
    
    elif choice == 4:
        value = input("Enter value to replace missing data: ")
        df.fillna(value, inplace=True)
        print("Missing values replaced.")

# -------------------------------
# 5. Descriptive Statistics
# -------------------------------
def descriptive_statistics():
    if df is None:
        print("Load dataset first!")
        return
    
    print("\n# Descriptive Statistics")
    print(df.describe())

# -------------------------------
# 6. Data Visualization
# -------------------------------
def data_visualization():
    global current_plot
    
    if df is None:
        print("Load dataset first!")
        return
    
    print("\n# Data Visualization")
    print("1. Bar Plot")
    print("2. Line Plot")
    print("3. Scatter Plot")
    print("4. Pie Chart")
    print("5. Histogram")
    print("6. Stack Plot")
    
    choice = int(input("Enter your choice: "))
    
    plt.figure()
    
    if choice == 1:
        x = input("Enter x-axis column: ")
        y = input("Enter y-axis column: ")
        sns.barplot(x=df[x], y=df[y])
    
    elif choice == 2:
        x = input("Enter x-axis column: ")
        y = input("Enter y-axis column: ")
        plt.plot(df[x], df[y])
    
    elif choice == 3:
        x = input("Enter x-axis column: ")
        y = input("Enter y-axis column: ")
        plt.scatter(df[x], df[y])
    
    elif choice == 4:
        col = input("Enter column for pie chart: ")
        df[col].value_counts().plot.pie(autopct='%1.1f%%')
    
    elif choice == 5:
        col = input("Enter column for histogram: ")
        plt.hist(df[col])
    
    elif choice == 6:
        cols = input("Enter columns separated by comma: ").split(',')
        df[cols].plot.area()
    
    plt.title("Visualization")
    plt.tight_layout()
    plt.show()
    
    current_plot = plt
    print("Visualization generated successfully!")

# -------------------------------
# 7. Save Visualization
# -------------------------------
def save_visualization():
    global current_plot
    
    if current_plot is None:
        print("No visualization to save!")
        return
    
    filename = input("Enter file name (e.g., plot.png): ")
    current_plot.savefig(filename)
    print(f"Visualization saved as {filename}")

# -------------------------------
# Main Menu
# -------------------------------
def main():
    while True:
        print("\n=== Data Analysis & Visualization Program ===")
        print("1. Load Dataset")
        print("2. Explore Data")
        print("3. Perform DataFrame Operations")
        print("4. Handle Missing Data")
        print("5. Generate Descriptive Statistics")
        print("6. Data Visualization")
        print("7. Save Visualization")
        print("8. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == '1':
            load_dataset()
        elif choice == '2':
            explore_data()
        elif choice == '3':
            dataframe_operations()
        elif choice == '4':
            handle_missing_data()
        elif choice == '5':
            descriptive_statistics()
        elif choice == '6':
            data_visualization()
        elif choice == '7':
            save_visualization()
        elif choice == '8':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice!")

# Run the program
if __name__ == "__main__":
    main()