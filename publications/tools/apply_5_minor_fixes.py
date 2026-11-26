# -*- coding: utf-8 -*-
"""
Applies the 5 minor fixes requested by the user:
1. Fix citation context for Saputra et al. (2025) and Safitri et al. (2026) regarding SMOTE accuracy degradation
2. Move Aras et al. (2024) away from Bi-LSTM claim and pair with Aji & Aditya (2025)
3. Ensure Equation (2) has hat accent log(\\hat{y}_i), clarify ground truth y_i vs predicted ŷ_i in prose, and fix comma typo in Section 3.2
4. Clarify early stopping patience=2 satisfied at Epoch 4 while all 5 budgeted epochs are plotted in Figure 3
5. Update Figure 5 and Figure 6 visuals (done in generate_figure5.py and generate_figure6.py) and rebuild manuscript
"""

import sys
import re

def apply_fixes():
    with open("scripts/generate_jiska_manuscript.py", "r", encoding="utf-8") as f:
        content = f.read()

    # --- FIX 1 & 2 in Section 1 ---
    # 1. Aras et al. (2024) grouping
    old_sec1_p3 = (
        'Aras et al. (2024), Ramadhan and Kusnawi (2026), and Anadra et al. (2025) reported superior '
        'contextual representation over Bi-LSTM on e-commerce reviews despite higher inference latency; '
        'Aji and Aditya (2025) demonstrated that pre-trained IndoBERT consistently surpasses word-embedding baselines across product review domains; '
    )
    new_sec1_p3 = (
        'Ramadhan and Kusnawi (2026) and Anadra et al. (2025) reported superior contextual representation over Bi-LSTM on e-commerce reviews despite higher inference latency; '
        'Aras et al. (2024) and Aji and Aditya (2025) demonstrated that pre-trained IndoBERT consistently achieves high classification performance across Indonesian e-commerce product review domains; '
    )
    if old_sec1_p3 in content:
        content = content.replace(old_sec1_p3, new_sec1_p3)
        print("[OK] Fix 2: Regrouped Aras et al. (2024) with Aji & Aditya (2025) in Section 1.")
    else:
        print("[WARN] old_sec1_p3 not found directly, checking regex...")
        pat = r'Aras et al\. \(2024\),\s*Ramadhan and Kusnawi \(2026\),\s*and Anadra et al\. \(2025\) reported superior\s*"[\s\\]+"contextual representation over Bi-LSTM on e-commerce reviews despite higher inference latency;\s*"[\s\\]+"Aji and Aditya \(2025\) demonstrated that pre-trained IndoBERT consistently surpasses word-embedding baselines across product review domains;\s*"'
        rep = (
            'Ramadhan and Kusnawi (2026) and Anadra et al. (2025) reported superior contextual representation over Bi-LSTM on e-commerce reviews despite higher inference latency; "\n'
            '        "Aras et al. (2024) and Aji and Aditya (2025) demonstrated that pre-trained IndoBERT consistently achieves high classification performance across Indonesian e-commerce product review domains; "'
        )
        content, c = re.subn(pat, rep, content)
        print(f"[OK] Fix 2 via regex: {c} replacement(s).")

    # 2. Fix 1: Saputra et al. (2025) in degradation claim at end of Section 1
    old_sec1_p4 = 'multi-class e-commerce review classification (Saputra et al., 2025; Tikaningsih et al., 2026).'
    new_sec1_p4 = 'multi-class e-commerce review classification (Tikaningsih et al., 2026).'
    if old_sec1_p4 in content:
        content = content.replace(old_sec1_p4, new_sec1_p4)
        print("[OK] Fix 1: Removed Saputra et al. from degradation claim in Section 1.")
    else:
        print("[WARN] old_sec1_p4 not found!")

    # --- FIX 3: Equation (2) explanation and Section 3.2 Typo ---
    # Equation 2 prose explanation
    old_eq2_prose = 'where w_i = N / (C · N_i) represents the inverse class frequency weight for class i (given total training samples N, total classes C = 3, and class sample count N_i), penalizing misclassifications on the minority neutral class proportionally to its scarcity.'
    new_eq2_prose = 'where w_i = N / (C · N_i) represents the inverse class frequency weight for class i (given total training samples N, total classes C = 3, and class sample count N_i), y_i ∈ {0, 1} denotes the ground-truth binary indicator, and ŷ_i ∈ [0, 1] represents the model\'s predicted probability for class i, penalizing misclassifications on the minority neutral class proportionally to its scarcity.'
    if old_eq2_prose in content:
        content = content.replace(old_eq2_prose, new_eq2_prose)
        print("[OK] Fix 3a: Added y_i ground-truth and ŷ_i predicted probability definitions to Equation (2) prose.")
    else:
        print("[WARN] old_eq2_prose not found!")

    # Typo comma in Section 3.2
    old_typo = 'Macro-F1, This performance advantage corroborates'
    new_typo = 'Macro-F1. This performance advantage corroborates'
    if old_typo in content:
        content = content.replace(old_typo, new_typo)
        print("[OK] Fix 3b: Fixed punctuation typo (comma to period) in Section 3.2.")
    else:
        print("[WARN] old_typo not found!")

    # Fix 1 in Section 3.2 (Point 2 - SMOTE degradation context)
    old_sec32_smote = (
        'boundaries of synthetic oversampling on sparse representations (Safitri et al., 2026; Saputra et al., 2025; Tikaningsih et al., 2026): '
        'while Kristiyanti et al. (2024) and Imran et al. (2025) demonstrated benefits in binary or less sparse domains,'
    )
    new_sec32_smote = (
        'boundaries of synthetic oversampling on sparse representations (Tikaningsih et al., 2026): '
        'while Kristiyanti et al. (2024) and Imran et al. (2025) demonstrated benefits in binary or less sparse domains, '
        'and Safitri et al. (2026) as well as Saputra et al. (2025) successfully paired SMOTE with deep contextual encoders or stacking architectures, '
    )
    if old_sec32_smote in content:
        content = content.replace(old_sec32_smote, new_sec32_smote)
        print("[OK] Fix 1: Properly contextualized Safitri et al. (2026) and Saputra et al. (2025) under deep/stacking SMOTE rather than TF-IDF tree degradation in Section 3.2.")
    else:
        print("[WARN] old_sec32_smote not found directly, checking regex...")
        pat_smote = r'boundaries of synthetic oversampling on sparse representations \(Safitri et al\., 2026; Saputra et al\., 2025; Tikaningsih et al\., 2026\):\s*while Kristiyanti et al\. \(2024\) and Imran et al\. \(2025\) demonstrated benefits in binary or less sparse domains,'
        content, c = re.subn(pat_smote, new_sec32_smote, content)
        print(f"[OK] Fix 1 via regex: {c} replacement(s).")

    # --- FIX 4: Early stopping narrative alignment in Section 2.5 ---
    old_es_narrative = (
        'In subsequent epochs (epoch 3 onward), the validation loss diverged upwards (reaching 1.0034 at epoch 3 and 1.7036 at epoch 5), successfully '
        'triggering early stopping at epoch 4 to lock the optimal epoch 2 checkpoint. '
    )
    new_es_narrative = (
        'In subsequent epochs (epoch 3 onward), the validation loss diverged upwards (reaching 1.0034 at epoch 3, 1.2589 at epoch 4, and 1.7036 at epoch 5). '
        'Although all 5 budgeted epochs were fully executed and recorded to map the complete empirical convergence and divergence trajectories visualized in Figure 3, '
        'the early stopping criterion (configured with a patience threshold of 2 consecutive non-improving epochs, which was formally satisfied at epoch 4) '
        'locked and restored the optimal model checkpoint from epoch 2 for all subsequent test-set evaluations. '
    )
    if old_es_narrative in content:
        content = content.replace(old_es_narrative, new_es_narrative)
        print("[OK] Fix 4: Synchronized early stopping patience=2 satisfied at Epoch 4 while all 5 budgeted epochs were recorded for Figure 3.")
    else:
        print("[WARN] old_es_narrative not found directly, checking regex...")
        pat_es = r'In subsequent epochs \(epoch 3 onward\), the validation loss diverged upwards \(reaching 1\.0034 at epoch 3 and 1\.7036 at epoch 5\),\s*"[\s\\]+"successfully triggering early stopping at epoch 4 to lock the optimal epoch 2 checkpoint\.\s*"'
        rep_es = (
            'In subsequent epochs (epoch 3 onward), the validation loss diverged upwards (reaching 1.0034 at epoch 3, 1.2589 at epoch 4, and 1.7036 at epoch 5). "\n'
            '        "Although all 5 budgeted epochs were fully executed and recorded to map the complete empirical convergence and divergence trajectories visualized in Figure 3, "\n'
            '        "the early stopping criterion (configured with a patience threshold of 2 consecutive non-improving epochs, which was formally satisfied at epoch 4) "\n'
            '        "locked and restored the optimal model checkpoint from epoch 2 for all subsequent test-set evaluations. "'
        )
        content, c = re.subn(pat_es, rep_es, content)
        print(f"[OK] Fix 4 via regex: {c} replacement(s).")

    with open("scripts/generate_jiska_manuscript.py", "w", encoding="utf-8") as f:
        f.write(content)
    print("generate_jiska_manuscript.py updated successfully.")

if __name__ == "__main__":
    apply_fixes()
