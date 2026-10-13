import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.patheffects as pe

def draw_cool_diagram(filename, title, boxes):
    # Dark mode / Cyberpunk theme
    bg_color = '#0b0f19'
    fig, ax = plt.subplots(figsize=(8, len(boxes)*1.6))
    fig.patch.set_facecolor(bg_color)
    ax.set_facecolor(bg_color)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, len(boxes)*2 + 1)
    ax.axis('off')
    
    # Title with glow effect
    txt = plt.title(title, fontsize=16, fontweight='bold', pad=20, color='#00ffff')
    txt.set_path_effects([pe.withStroke(linewidth=3, foreground='#0055ff')])
    
    y = len(boxes) * 2 - 1
    for i, text in enumerate(boxes):
        if i == 0 or i == len(boxes) - 1:
            edge, face, text_color, glow = '#00ff41', '#001a08', '#e0ffe8', '#009927'  # Neon Green
        else:
            edge, face, text_color, glow = '#00ffff', '#00131a', '#e0ffff', '#007799'  # Neon Cyan
            
        # Draw Box with glow
        props = dict(boxstyle="round,pad=1.0", facecolor=face, edgecolor=edge, linewidth=2.5)
        # Add a subtle shadow box behind for glow effect
        shadow_props = dict(boxstyle="round,pad=1.1", facecolor='none', edgecolor=glow, linewidth=6, alpha=0.3)
        ax.text(5, y + 0.6, " ", ha='center', va='center', bbox=shadow_props)
        
        t = ax.text(5, y + 0.6, text, ha='center', va='center', fontsize=12, fontweight='bold', color=text_color, bbox=props)
        y -= 2
        
    y = len(boxes) * 2 - 1
    for _ in range(len(boxes) - 1):
        # Neon purple arrows
        ax.annotate('', xy=(5, y-1.2), xytext=(5, y), 
                    arrowprops=dict(arrowstyle='-|>', lw=3, color='#ff00ff', mutation_scale=20))
        y -= 2
        
    plt.savefig(filename, dpi=250, bbox_inches='tight', facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()

# Diagram 1: MLP
boxes_mlp = [
    "INPUT: TF-IDF Vector (8000 features)",
    "HIDDEN LAYER 1: Linear(512) \u2192 BN \u2192 ReLU \u2192 Dropout",
    "HIDDEN LAYER 2: Linear(256) \u2192 BN \u2192 ReLU \u2192 Dropout",
    "HIDDEN LAYER 3: Linear(128) \u2192 ReLU \u2192 Dropout",
    "OUTPUT: Raw Logits (A, B, C, D, E)"
]
draw_cool_diagram('diagram_mlp.png', 'Model 1: Custom PyTorch MLP Architecture', boxes_mlp)

# Diagram 2: DeBERTa
boxes_deb = [
    "INPUT: Prompt (Premise) + Option (Hypothesis)",
    "DeBERTa-v3 Tokenizer (Sub-word encoding)",
    "Pre-trained Transformer (Disentangled Attention)",
    "NLI Classification Head (Entailment Logic)",
    "OUTPUT: Option Confidence Score"
]
draw_cool_diagram('diagram_deberta.png', 'Model 2: Zero-Shot DeBERTa NLI Pipeline', boxes_deb)

# Diagram 3: SBERT
boxes_sbert = [
    "INPUT: New Test Question",
    "Sentence-BERT (all-MiniLM-L6-v2) Encoding",
    "Dense Vector Embedding (384-dimensional)",
    "Cosine Similarity Search vs Knowledge Base",
    "Fuzzy String Match on Best Option",
    "OUTPUT: Rank-1 Predicted Answer"
]
draw_cool_diagram('diagram_sbert.png', 'Model 3: Semantic Search (SBERT) Pipeline', boxes_sbert)

print("Cool diagrams generated successfully.")
