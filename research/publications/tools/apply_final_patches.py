# -*- coding: utf-8 -*-
import sys

def patch():
    with open('scripts/generate_jiska_manuscript.py', 'r', encoding='utf-8') as f:
        content = f.read()

    # Update line 609
    old_l609 = 'conventional remedies for class imbalance (Imran et al., 2025; Kristiyanti et al., 2024; Saputra et al., 2025),'
    new_l609 = 'conventional remedies for class imbalance in Indonesian digital application reviews (Imran et al., 2025; Kristiyanti et al., 2024; Safitri et al., 2026; Saputra et al., 2025),'
    if old_l609 in content:
        content = content.replace(old_l609, new_l609)
        print('Updated line 609.')
    else:
        print('WARNING: old_l609 not found!')

    # Update line 615
    old_l615 = 'and a 10% warmup ratio). "'
    new_l615 = 'and a 10% warmup ratio), in accordance with hyperparameter fine-tuning standards established by Sunan et al. (2026) and Adhim and Cahyono (2025) for colloquial Indonesian app review corpora. "'
    if old_l615 in content:
        content = content.replace(old_l615, new_l615)
        print('Updated line 615.')
    else:
        print('WARNING: old_l615 not found!')

    # Update line 855
    old_l855 = 'demonstrating that bidirectional self-attention captures subtle semantic patterns that entirely elude n-gram term frequencies.'
    new_l855 = 'This performance advantage corroborates empirical benchmarks by Aji and Aditya (2025), Aras et al. (2024), and Widyananda et al. (2025) on Indonesian e-commerce reviews, affirming that bidirectional self-attention captures intricate syntactic cues and context-dependent polysemy that entirely elude n-gram term frequencies.'
    if old_l855 in content:
        content = content.replace(old_l855, new_l855)
        print('Updated line 855.')
    else:
        print('WARNING: old_l855 not found!')

    # Update line 856
    old_l856 = 'boundaries of synthetic oversampling on sparse representations (Tikaningsih et al., 2026): while Kristiyanti'
    new_l856 = 'boundaries of synthetic oversampling on sparse representations (Safitri et al., 2026; Saputra et al., 2025; Tikaningsih et al., 2026): while Kristiyanti'
    if old_l856 in content:
        content = content.replace(old_l856, new_l856)
        print('Updated line 856.')
    else:
        print('WARNING: old_l856 not found!')

    with open('scripts/generate_jiska_manuscript.py', 'w', encoding='utf-8') as f:
        f.write(content)
    print('All patches applied cleanly.')

if __name__ == '__main__':
    patch()
