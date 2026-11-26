import os
import matplotlib.pyplot as plt
import numpy as np

# Set academic typography and high DPI
plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['axes.edgecolor'] = '#333333'
plt.rcParams['axes.linewidth'] = 0.8

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.8), dpi=300)

# ==============================================================================
# SUBPLOT A: Multi-Metric Executive Comparison across Core Paradigms
# ==============================================================================
models = ['Random Forest\n(TF-IDF)', 'XGBoost\n(TF-IDF)', 'IndoBERTweet\n(Social-Domain)', 'IndoBERT\n(Proposed Best)']
metrics = ['Overall Accuracy', 'Macro-F1', 'Neutral F1 (Minority)', 'ROC-AUC (x100)']

# Data values in percentages (RF Accuracy corrected to 62.60%, XLM-RoBERTa removed)
data = {
    'Overall Accuracy': [62.60, 64.08, 63.46, 65.26],
    'Macro-F1': [48.27, 53.05, 61.23, 61.76],
    'Neutral F1 (Minority)': [7.31, 18.39, 42.23, 40.73],
    'ROC-AUC (x100)': [74.30, 75.40, 80.16, 80.55]
}

x = np.arange(len(models))
width = 0.18
offsets = [-1.5 * width, -0.5 * width, 0.5 * width, 1.5 * width]
colors = ['#4A90E2', '#50E3C2', '#F5A623', '#9013FE']

for i, (metric, vals) in enumerate(data.items()):
    rects = ax1.bar(x + offsets[i], vals, width, label=metric, color=colors[i], alpha=0.88, edgecolor='#222222', linewidth=0.6)
    # Add data labels on top of bars
    for rect in rects:
        h = rect.get_height()
        ax1.annotate(f'{h:.1f}%',
                     xy=(rect.get_x() + rect.get_width() / 2, h),
                     xytext=(0, 3),  # 3 points vertical offset
                     textcoords="offset points",
                     ha='center', va='bottom', fontsize=7.5, fontweight='bold', color='#111111', rotation=90)

ax1.set_ylabel('Performance Score (%)', fontsize=11, fontweight='bold', labelpad=6)
ax1.set_title('(a) Multi-Criteria Performance Benchmark Across Architectures', fontsize=11.5, fontweight='bold', pad=12)
ax1.set_xticks(x)
ax1.set_xticklabels(models, fontsize=9.5, fontweight='semibold')
ax1.set_ylim(0, 95)
ax1.grid(axis='y', linestyle='--', alpha=0.4, color='#888888')
ax1.legend(loc='upper left', frameon=True, facecolor='#ffffff', edgecolor='#cccccc', fontsize=8.5, ncol=2)

# Highlight IndoBERT column in ax1 with a subtle background box
ax1.axvspan(2.55, 3.45, facecolor='#eaf2f8', alpha=0.6, zorder=0, linestyle=':', edgecolor='#2980b9', linewidth=1.2)
ax1.text(3, 88, 'BEST OVERALL', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#1a5276',
         bbox=dict(boxstyle='round,pad=0.3', facecolor='#d4efdf', edgecolor='#27ae60', linewidth=1))

# ==============================================================================
# SUBPLOT B: 2D Strategic Decision Landscape (Macro-F1 vs Neutral F1)
# ==============================================================================
# Models, coordinates (Macro-F1, Neutral-F1), marker size based on ROC-AUC, colors (XLM-RoBERTa removed)
landscape_data = [
    ('Random Forest', 48.27, 7.31, 74.30, '#c0392b', 's', (-25, -16)),
    ('RF + SMOTE', 53.40, 24.49, 73.83, '#e67e22', 'o', (-30, 10)),
    ('XGBoost', 53.05, 18.39, 75.40, '#d35400', 's', (10, -15)),
    ('XGBoost + SMOTE', 53.96, 26.58, 75.23, '#f39c12', 'o', (10, -14)),
    ('IndoBERTweet', 61.23, 42.23, 80.16, '#2980b9', 'D', (-40, 12)),
    ('IndoBERT (Proposed)', 61.76, 40.73, 80.55, '#1e8449', '*', (15, -12)),
]

# Shaded background zones
ax2.axhspan(0, 22, xmin=0, xmax=1, color='#fadbd8', alpha=0.45, zorder=0)
ax2.text(49.5, 3.5, 'NEUTRAL COLLAPSE ZONE\n(Classical Ensembles Fail on Minority Constructive Feedback)', 
         fontsize=8, fontweight='bold', color='#922b21', alpha=0.85, ha='left')

ax2.axhspan(37, 48, xmin=0.55, xmax=1, color='#d4efdf', alpha=0.45, zorder=0)
ax2.text(58.5, 45.8, 'CONTEXTUAL SUPERIORITY FRONTIER\n(High Macro-F1 & Restored Neutral Visibility)', 
         fontsize=8, fontweight='bold', color='#196f3d', alpha=0.85, ha='center')

# Plot points
for name, mf1, nf1, auc, col, m, text_offset in landscape_data:
    sz = (auc - 70) * 35  # Scale size with ROC-AUC
    if name == 'IndoBERT (Proposed)':
        sz = 380
        ax2.scatter(mf1, nf1, s=sz, color='#27ae60', marker='*', edgecolor='#145a32', linewidth=1.5, zorder=5)
    else:
        ax2.scatter(mf1, nf1, s=sz, color=col, marker=m, edgecolor='#333333', linewidth=0.8, alpha=0.9, zorder=4)
    
    # Text annotation
    fontw = 'bold' if 'IndoBERT' in name else 'normal'
    ax2.annotate(name, (mf1, nf1), xytext=text_offset, textcoords='offset points',
                 fontsize=8.2, fontweight=fontw, color='#111111',
                 arrowprops=dict(arrowstyle='->', color='#555555', lw=0.6) if abs(text_offset[0]) > 20 else None)

# Add best model callout box
callout_text = (
    "WINNING ARCHITECTURE: IndoBERT\n"
    "• Highest Macro-F1: 61.76% (+8.71% vs XGBoost)\n"
    "• Overall Accuracy: 65.26% | ROC-AUC: 0.8055\n"
    "• Neutral F1 Restored: 40.73% (+22.34% vs XGBoost)\n"
    "• McNemar Neutral Significance: $\\chi^2=78.64$ ($p < 10^{-16}$)"
)
ax2.text(46.7, 37.0, callout_text, fontsize=7.6, fontweight='semibold', color='#0b5345',
         bbox=dict(boxstyle='round,pad=0.4', facecolor='#e8f8f5', edgecolor='#1abc9c', linewidth=1.2))

# Arrow showing progression
ax2.annotate('', xy=(61.2, 40.5), xytext=(48.5, 8.5),
             arrowprops=dict(arrowstyle='-|>', color='#2980b9', lw=1.5, linestyle='--', mutation_scale=15))
ax2.text(53.2, 23.5, 'Paradigm Shift:\nN-gram → Contextual Deep Learning', 
         fontsize=7.8, fontweight='bold', color='#2471a3', rotation=34, ha='center')

ax2.set_xlabel('Overall Macro-F1 Score (%)', fontsize=11, fontweight='bold', labelpad=6)
ax2.set_ylabel('Minority Neutral Class F1-Score (%)', fontsize=11, fontweight='bold', labelpad=6)
ax2.set_title('(b) Strategic Decision Landscape: Macro-F1 vs. Neutral Collapse Resolution', fontsize=11.5, fontweight='bold', pad=12)
ax2.set_xlim(46.5, 63.5)
ax2.set_ylim(0, 48)
ax2.grid(True, linestyle='--', alpha=0.4, color='#888888')

plt.tight_layout()
os.makedirs('paper_assets', exist_ok=True)
output_path = 'paper_assets/figure6_executive_summary_benchmark.png'
plt.savefig(output_path, dpi=300, bbox_inches='tight')
plt.close()
print(f"Successfully generated Figure 6 at: {output_path}")
