import os
import matplotlib.pyplot as plt
import seaborn as sns

def generate_figure3():
    epochs = [1, 2, 3, 4, 5]
    train_losses = [0.9182, 0.8312, 0.6690, 0.4836, 0.2973]
    eval_losses = [0.9110, 0.8857, 1.0034, 1.2358, 1.7036]
    eval_f1_macros = [0.5641, 0.5883, 0.5356, 0.5692, 0.5488]

    plt.figure(figsize=(10, 4.8), dpi=300)
    sns.set_theme(style="whitegrid", font="DejaVu Sans")

    # Subplot A: Loss
    plt.subplot(1, 2, 1)
    plt.plot(epochs, train_losses, marker="o", color="#d9534f", label="Training Loss", linewidth=2)
    plt.plot(epochs, eval_losses, marker="s", color="#0275d8", label="Validation Loss", linewidth=2)
    plt.annotate("Optimal Min: 0.8857", xy=(2, 0.8857), xytext=(2.2, 0.75),
                 arrowprops=dict(arrowstyle="->", color="#0275d8", lw=1),
                 fontsize=8.5, fontweight="bold", color="#0275d8")
    plt.title("(a) Weighted Cross-Entropy Loss Across Epochs", fontsize=11, fontweight="bold")
    plt.xlabel("Epoch", fontsize=10, fontweight="bold")
    plt.ylabel("Loss", fontsize=10, fontweight="bold")
    plt.xticks(epochs)
    plt.ylim(0.2, 1.9)
    plt.legend(frameon=True, facecolor="#ffffff", edgecolor="#cccccc")

    # Subplot B: Validation Macro-F1
    plt.subplot(1, 2, 2)
    plt.plot(epochs, eval_f1_macros, marker="^", color="#2e6f40", label="Validation Macro-F1", linewidth=2)
    plt.annotate("Apex Peak: 58.83%", xy=(2, 0.5883), xytext=(2.2, 0.61),
                 arrowprops=dict(arrowstyle="->", color="#2e6f40", lw=1),
                 fontsize=8.5, fontweight="bold", color="#2e6f40")
    plt.title("(b) Validation Macro-F1 Trajectory", fontsize=11, fontweight="bold")
    plt.xlabel("Epoch", fontsize=10, fontweight="bold")
    plt.ylabel("Macro-F1 Score", fontsize=10, fontweight="bold")
    plt.xticks(epochs)
    plt.ylim(0.50, 0.65)
    plt.legend(frameon=True, facecolor="#ffffff", edgecolor="#cccccc")

    plt.suptitle("Figure 3. IndoBERT Convergence Trajectories with Class-Weighted Loss (Epochs 1-5)", fontsize=12, fontweight="bold", y=1.02)
    plt.tight_layout()
    os.makedirs("paper_assets", exist_ok=True)
    out_path = "paper_assets/figure3_training_curves_indobert.png"
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"Successfully generated clean Figure 3 at: {out_path}")

if __name__ == "__main__":
    generate_figure3()
