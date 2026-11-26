# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')

def apply_remaining():
    with open("scripts/generate_jiska_manuscript.py", "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Aras et al. grouping
    old_aras = (
        'Aras et al. (2024), Ramadhan and Kusnawi (2026), and Anadra et al. (2025) reported superior "\n'
        '        "contextual representation over Bi-LSTM on e-commerce reviews despite higher inference latency; Aji and Aditya (2025) demonstrated that pre-trained IndoBERT consistently surpasses word-embedding baselines across product review domains; '
    )
    new_aras = (
        'Ramadhan and Kusnawi (2026) and Anadra et al. (2025) reported superior contextual representation over Bi-LSTM on e-commerce reviews despite higher inference latency; "\n'
        '        "Aras et al. (2024) and Aji and Aditya (2025) demonstrated that pre-trained IndoBERT consistently achieves high classification performance across Indonesian e-commerce product review domains; '
    )
    if old_aras in content:
        content = content.replace(old_aras, new_aras)
        print("[OK] Fix 2: Regrouped Aras et al. (2024) with Aji & Aditya (2025).")
    else:
        print("[SKIP] Fix 2 already applied.")

    # 2. Equation 2 prose
    old_eq2 = (
        '"where w_i = N / (C · N_i) represents the inverse class frequency weight for class i (given total training samples N, total classes C = 3, and class sample count N_i), "\n'
        '        "penalizing misclassifications on the minority neutral class proportionally to its scarcity.'
    )
    new_eq2 = (
        '"where w_i = N / (C · N_i) represents the inverse class frequency weight for class i (given total training samples N, total classes C = 3, and class sample count N_i), "\n'
        '        "y_i ∈ {0, 1} denotes the ground-truth binary indicator, and ŷ_i ∈ [0, 1] represents the model\'s predicted probability for class i, "\n'
        '        "penalizing misclassifications on the minority neutral class proportionally to its scarcity.'
    )
    if old_eq2 in content:
        content = content.replace(old_eq2, new_eq2)
        print("[OK] Fix 3a: Added y_i ground-truth and y_hat_i predicted probability to Equation 2 prose.")
    else:
        print("[SKIP/CHECK] old_eq2 not found directly.")

    # 3. Early stopping narrative
    old_es = (
        'the validation loss diverged upwards (reaching 1.0034 at epoch 3 and 1.7036 at epoch 5), successfully "\n'
        '        "triggering early stopping at epoch 4 to lock the optimal epoch 2 checkpoint. '
    )
    new_es = (
        'the validation loss diverged upwards (reaching 1.0034 at epoch 3, 1.2589 at epoch 4, and 1.7036 at epoch 5). "\n'
        '        "Although all 5 budgeted epochs were fully executed and recorded to map the complete empirical convergence and divergence trajectories visualized in Figure 3, "\n'
        '        "the early stopping criterion (configured with a patience threshold of 2 consecutive non-improving epochs, which was formally satisfied at epoch 4) "\n'
        '        "locked and restored the optimal model checkpoint from epoch 2 for all subsequent test-set evaluations. '
    )
    if old_es in content:
        content = content.replace(old_es, new_es)
        print("[OK] Fix 4: Synchronized early stopping narrative with Figure 3 full 5-epoch trajectory.")
    else:
        print("[SKIP/CHECK] old_es not found directly.")

    with open("scripts/generate_jiska_manuscript.py", "w", encoding="utf-8") as f:
        f.write(content)
    print("All remaining fixes processed.")

if __name__ == "__main__":
    apply_remaining()
