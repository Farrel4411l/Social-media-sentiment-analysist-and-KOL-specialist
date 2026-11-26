import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def generate_figure5():
    # Read per-class metrics
    csv_path = "data/results/table3_per_class_metrics.csv"
    if not os.path.exists(csv_path):
        csv_path = "paper_assets/table3_per_class_metrics.csv"
    
    df = pd.read_csv(csv_path)
    
    # Filter to primary models: Random Forest, XGBoost, IndoBERT, IndoBERTweet
    df['F1_Numeric'] = df['F1-Score'].str.rstrip('%').astype(float)
    
    # Map model names for clean display
    model_map = {
        'Random Forest (TF-IDF)': 'Random Forest',
        'XGBoost (TF-IDF)': 'XGBoost',
        'IndoBERT (Fine-Tuned)': 'IndoBERT (Proposed)',
        'IndoBERTweet (Fine-Tuned)': 'IndoBERTweet'
    }
    df['Model_Display'] = df['Model'].map(model_map)
    
    # Order models
    model_order = ['Random Forest', 'XGBoost', 'IndoBERTweet', 'IndoBERT (Proposed)']
    palette = ['#708090', '#e67e22', '#2980b9', '#2e6f40']
    
    plt.figure(figsize=(10, 5.8), dpi=300)
    sns.set_theme(style="whitegrid", font="DejaVu Sans")
    
    ax = sns.barplot(
        data=df,
        x="Sentiment_Class",
        y="F1_Numeric",
        hue="Model_Display",
        hue_order=model_order,
        palette=palette
    )
    
    # Clean professional title without "(Opsi B)"
    plt.title("Per-Class F1-Score Comparison Across Model Architectures", fontsize=12.5, pad=15, fontweight="bold")
    plt.xlabel("Sentiment Class", fontsize=11, labelpad=8, fontweight="bold")
    plt.ylabel("F1-Score (%)", fontsize=11, labelpad=8, fontweight="bold")
    plt.ylim(0, 106)
    plt.legend(title="Model Architecture", loc="upper right", frameon=True, facecolor="#ffffff", edgecolor="#cccccc")
    
    for p in ax.patches:
        h = p.get_height()
        if h > 0:
            ax.annotate(f"{h:.1f}%", (p.get_x() + p.get_width() / 2.0, h),
                        ha="center", va="bottom", fontsize=8.5, xytext=(0, 3), textcoords="offset points", fontweight="bold")
            
    plt.tight_layout()
    os.makedirs("paper_assets", exist_ok=True)
    out_path = "paper_assets/figure5_f1_comparison_barplot.png"
    plt.savefig(out_path, dpi=300)
    plt.close()
    print(f"Successfully generated clean Figure 5 at: {out_path}")

if __name__ == "__main__":
    generate_figure5()
