import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import skew
from matplotlib.animation import FuncAnimation

# =====================================================
# PROFESSIONAL PLOT STYLE
# =====================================================

plt.style.use('seaborn-v0_8-whitegrid')


# =====================================================
# FUNCTION 1 - LOAD DATA
# =====================================================

def load_data(filepath):

    try:

        df = pd.read_csv(filepath)

        print("Dataset loaded successfully.")

        return df

    except FileNotFoundError:

        print("File not found.")

        return None

    except Exception as e:

        print("Error:", e)

        return None


# =====================================================
# FUNCTION 2 - CLEAN DATA
# =====================================================

def clean_data(df):

    try:

        # Remove duplicates
        df = df.drop_duplicates()

        # Remove missing values
        df = df.dropna()

        # Convert columns to numeric
        numeric_columns = [
            "down_time",
            "up_time",
            "action_time",
            "cursor_position",
            "word_count",
            "id_nb",
            "down_event_nb",
            "up_event_nb",
            "text_change_nb"
        ]

        for col in numeric_columns:

            df[col] = pd.to_numeric(
                df[col],
                errors='coerce'
            )

        # Remove invalid rows
        df = df.dropna()

        print("Data cleaned successfully.")

        return df

    except Exception as e:

        print("Cleaning error:", e)

        return df


# =====================================================
# FUNCTION 3 - APPLY FILTER
# =====================================================

def apply_filter(df):

    filtered_df = df[
        (df["word_count"] > 50) &
        (df["action_time"] > 1000)
    ]

    print("Unique filter applied.")

    return filtered_df


# =====================================================
# FUNCTION 4 - DESCRIPTIVE STATISTICS
# =====================================================

def descriptive_statistics(df):

    tokens = df["word_count"]

    mean_value = np.mean(tokens)

    median_value = np.median(tokens)

    std_value = np.std(tokens)

    variance_value = np.var(tokens)

    skewness_value = skew(tokens)

    print("\n===== STATISTICS =====")

    print("Mean:", mean_value)

    print("Median:", median_value)

    print("Standard Deviation:", std_value)

    print("Variance:", variance_value)

    print("Skewness:", skewness_value)


# =====================================================
# FUNCTION 5 - CORRELATION ANALYSIS
# =====================================================

def correlation_analysis(df):

    correlation = df[
        [
            "down_time",
            "up_time",
            "action_time",
            "cursor_position",
            "word_count",
            "text_change_nb"
        ]
    ].corr()

    print("\n===== CORRELATION MATRIX =====")

    print(correlation)

    return correlation


# =====================================================
# FUNCTION 6 - PROFESSIONAL STATIC GRAPHS
# =====================================================

def create_static_graphs(df, correlation):

    # =================================================
    # HISTOGRAM
    # =================================================

    plt.figure(figsize=(10, 6))

    mean_value = df["word_count"].mean()

    plt.hist(
        df["word_count"],
        bins=20,
        color="#1f77b4",
        edgecolor="black",
        alpha=0.85
    )

    plt.axvline(
        mean_value,
        color="red",
        linestyle="--",
        linewidth=2,
        label=f"Mean ({mean_value:.2f})"
    )

    plt.title(
        "AIP-04: Token Generation Performance Profile",
        fontsize=14,
        fontweight='bold'
    )

    plt.xlabel(
        "Generated Word Count",
        fontsize=11
    )

    plt.ylabel(
        "Frequency",
        fontsize=11
    )

    plt.legend()

    plt.tight_layout()

    plt.savefig(
        "outputs/histogram.png",
        dpi=300
    )

    plt.close()

    # =================================================
    # BOXPLOT
    # =================================================

    plt.figure(figsize=(10, 6))

    sns.boxplot(
        x=df["action_time"],
        color="#17becf",
        width=0.4
    )

    plt.title(
        "Action Time Distribution Analysis",
        fontsize=14,
        fontweight='bold'
    )

    plt.xlabel(
        "Action Time",
        fontsize=11
    )

    plt.tight_layout()

    plt.savefig(
        "outputs/boxplot.png",
        dpi=300
    )

    plt.close()

    # =================================================
    # HEATMAP
    # =================================================

    plt.figure(figsize=(10, 7))

    sns.heatmap(
        correlation,
        annot=True,
        cmap="Blues",
        linewidths=0.5,
        fmt=".2f"
    )

    plt.title(
        "Feature Correlation Heatmap",
        fontsize=14,
        fontweight='bold'
    )

    plt.tight_layout()

    plt.savefig(
        "outputs/heatmap.png",
        dpi=300
    )

    plt.close()

    print("Professional graphs created.")


# =====================================================
# FUNCTION 7 - PROFESSIONAL ANIMATION 1
# =====================================================

def animation_tokens(df):

    fig, ax = plt.subplots(figsize=(10, 5))

    x = []

    y = []

    def update(frame):

        x.append(frame)

        y.append(df["word_count"].iloc[frame])

        ax.clear()

        ax.plot(
            x,
            y,
            color="#1f77b4",
            linewidth=2
        )

        ax.fill_between(
            x,
            y,
            color="#1f77b4",
            alpha=0.25
        )

        ax.set_title(
            "Token Generation Timeline",
            fontsize=14,
            fontweight='bold'
        )

        ax.set_xlabel("Session Index")

        ax.set_ylabel("Word Count")

        ax.grid(True)

    ani = FuncAnimation(
        fig,
        update,
        frames=range(min(len(df), 100)),
        interval=500,
        repeat=False
    )

    ani.save(
        "animations/token_animation.gif",
        writer='pillow',
        fps=4,
        dpi=200
    )

    print("Professional animation 1 created.")


# =====================================================
# FUNCTION 8 - PROFESSIONAL ANIMATION 2
# =====================================================

def animation_latency(df):

    fig, ax = plt.subplots(figsize=(10, 5))

    x = []

    y = []

    def update(frame):

        x.append(frame)

        y.append(df["action_time"].iloc[frame])

        ax.clear()

        ax.plot(
            x,
            y,
            color="#17becf",
            linewidth=2
        )

        ax.fill_between(
            x,
            y,
            color="#17becf",
            alpha=0.25
        )

        ax.set_title(
            "Action Time Performance Timeline",
            fontsize=14,
            fontweight='bold'
        )

        ax.set_xlabel("Session Index")

        ax.set_ylabel("Action Time")

        ax.grid(True)

    ani = FuncAnimation(
        fig,
        update,
        frames=range(min(len(df), 100)),
        interval=500,
        repeat=False
    )

    ani.save(
        "animations/latency_animation.gif",
        writer='pillow',
        fps=4,
        dpi=200
    )

    print("Professional animation 2 created.")


# =====================================================
# FUNCTION 9 - SAVE CLEAN DATA
# =====================================================

def save_clean_data(df):

    df.to_csv(
        "data/dataset_cleaned.csv",
        index=False
    )

    print("Cleaned dataset saved.")


# =====================================================
# MAIN PROGRAM
# =====================================================

def main():

    df = load_data(
        "data/dataset_original.csv"
    )

    if df is None:
        return

    df = clean_data(df)

    df = apply_filter(df)

    descriptive_statistics(df)

    correlation = correlation_analysis(df)

    create_static_graphs(df, correlation)

    animation_tokens(df)

    animation_latency(df)

    save_clean_data(df)

    print("\nPROJECT COMPLETED.")


# =====================================================
# RUN PROGRAM
# =====================================================

if __name__ == "__main__":
    main()