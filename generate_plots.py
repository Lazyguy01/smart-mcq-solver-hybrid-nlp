import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# 1. Answer Distribution
labels = ['A', 'B', 'C', 'D', 'E']
counts = [369, 490, 459, 358, 324]
plt.figure(figsize=(8, 5))
sns.barplot(x=labels, y=counts, palette='viridis')
plt.title('Training Set Answer Distribution')
plt.xlabel('Options')
plt.ylabel('Frequency')
for i, v in enumerate(counts):
    plt.text(i, v + 5, str(v), ha='center')
plt.savefig('answer_dist.png', dpi=150, bbox_inches='tight')
plt.close()

# 2. Model Comparison
models = ['Model 1 (MLP)', 'Model 2 (DeBERTa)', 'Model 3 (SBERT)']
map3_scores = [1.00, 0.54, 0.99]
plt.figure(figsize=(8, 5))
sns.barplot(x=models, y=map3_scores, palette='coolwarm')
plt.title('MAP@3 Performance Comparison')
plt.ylabel('MAP@3 Score')
plt.ylim(0, 1.1)
for i, v in enumerate(map3_scores):
    plt.text(i, v + 0.02, str(v), ha='center')
plt.savefig('model_compare.png', dpi=150, bbox_inches='tight')
plt.close()
print("Plots generated.")
