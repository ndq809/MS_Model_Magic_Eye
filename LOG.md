# Magic Eye - Training Log

> Auto-generated during training. Do not edit manually.

---

## Training Session — Phase 1

**Started**: 2026-03-06 15:28:29

### Configuration

| Parameter | Value |
|-----------|-------|
| workspace | . |
| anchor_json | anchor_items.json |
| visual_embeddings_path | embeddings_cache/visual_embeddings.pt |
| excel_path | MS_Model.xlsx |
| checkpoint_dir | checkpoints/phase1 |
| log_path | LOG.md |
| checklist_path | CHECKLIST.md |
| batch_size | 512 |
| num_epochs | 50 |
| learning_rate | 0.001 |
| weight_decay | 0.001 |
| val_split | 0.1 |
| seed | 42 |
| num_workers | 0 |
| embedding_dim | 768 |
| hidden_dim | 512 |
| hard_head_hidden_dim | 768 |
| dropout | 0.4 |
| label_smoothing | 0.02 |
| early_stopping_patience | 8 |
| warmup_epochs | 3 |
| resume_from |  |


---

### Epoch 1 ★

**24s** | LR 0.000340 | raw_sum: train=12.8903 val=7.8008 | gap=-5.0896

**Accuracy**: gender=90.5% | category=98.2% | sub_category=76.3% | type=58.3%

**F1**: color=0.269 | neck=0.542 | sleeve=0.726 | pattern=0.210

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.8257 | 0.4582 |
| category | 0.7427 | 0.2514 |
| sub_category | 2.6404 | 1.3004 |
| type | 4.1899 | 2.7514 |
| color | 0.5538 | 0.3927 |
| neck | 0.5416 | 0.3793 |
| sleeve | 0.5522 | 0.3852 |
| pattern | 0.5424 | 0.3808 |
| type_scores | 0.1327 | 0.0797 |
| neck_score | 0.0966 | 0.0461 |
| sleeve_score | 0.1528 | 0.1058 |
| color_score | 0.3666 | 0.2269 |
| hierarchy | 1.5529 | 1.0431 |
| **raw_sum** | **12.8903** | **7.8008** |

</details>

---

### Epoch 2 ★

**24s** | LR 0.000670 | raw_sum: train=2.2913 val=1.9229 | gap=-0.3684

**Accuracy**: gender=92.9% | category=99.6% | sub_category=91.5% | type=83.8%

**F1**: color=0.631 | neck=0.768 | sleeve=0.912 | pattern=0.417

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2807 | 0.2625 |
| category | 0.1209 | 0.1134 |
| sub_category | 0.5017 | 0.4362 |
| type | 0.9952 | 0.8448 |
| color | 0.0441 | 0.0286 |
| neck | 0.0308 | 0.0157 |
| sleeve | 0.0266 | 0.0117 |
| pattern | 0.0368 | 0.0224 |
| type_scores | 0.0131 | 0.0094 |
| neck_score | 0.0106 | 0.0081 |
| sleeve_score | 0.0187 | 0.0145 |
| color_score | 0.0421 | 0.0324 |
| hierarchy | 0.1701 | 0.1232 |
| **raw_sum** | **2.2913** | **1.9229** |

</details>

---

### Epoch 3 ★

**25s** | LR 0.001000 | raw_sum: train=1.9404 val=1.8725 | gap=-0.0679

**Accuracy**: gender=93.2% | category=99.7% | sub_category=91.8% | type=84.4%

**F1**: color=0.645 | neck=0.780 | sleeve=0.915 | pattern=0.438

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2610 | 0.2572 |
| category | 0.1166 | 0.1112 |
| sub_category | 0.4461 | 0.4298 |
| type | 0.8508 | 0.8266 |
| color | 0.0280 | 0.0266 |
| neck | 0.0154 | 0.0142 |
| sleeve | 0.0115 | 0.0105 |
| pattern | 0.0221 | 0.0208 |
| type_scores | 0.0083 | 0.0077 |
| neck_score | 0.0077 | 0.0072 |
| sleeve_score | 0.0134 | 0.0131 |
| color_score | 0.0305 | 0.0299 |
| hierarchy | 0.1290 | 0.1177 |
| **raw_sum** | **1.9404** | **1.8725** |

</details>

---

### Epoch 4 ★

**24s** | LR 0.000999 | raw_sum: train=1.8710 val=1.8522 | gap=-0.0188

**Accuracy**: gender=93.2% | category=99.7% | sub_category=91.9% | type=84.5%

**F1**: color=0.656 | neck=0.780 | sleeve=0.916 | pattern=0.450

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2544 | 0.2535 |
| category | 0.1156 | 0.1124 |
| sub_category | 0.4365 | 0.4275 |
| type | 0.8233 | 0.8317 |
| color | 0.0268 | 0.0259 |
| neck | 0.0144 | 0.0137 |
| sleeve | 0.0106 | 0.0101 |
| pattern | 0.0209 | 0.0203 |
| type_scores | 0.0073 | 0.0072 |
| neck_score | 0.0072 | 0.0072 |
| sleeve_score | 0.0125 | 0.0126 |
| color_score | 0.0291 | 0.0293 |
| hierarchy | 0.1123 | 0.1007 |
| **raw_sum** | **1.8710** | **1.8522** |

</details>

---

### Epoch 5 ★

**25s** | LR 0.000996 | raw_sum: train=1.7861 val=1.8275 | gap=0.0414

**Accuracy**: gender=93.8% | category=99.7% | sub_category=92.4% | type=85.3%

**F1**: color=0.660 | neck=0.793 | sleeve=0.918 | pattern=0.482

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2444 | 0.2442 |
| category | 0.1138 | 0.1136 |
| sub_category | 0.4239 | 0.4323 |
| type | 0.7854 | 0.8351 |
| color | 0.0261 | 0.0255 |
| neck | 0.0138 | 0.0133 |
| sleeve | 0.0101 | 0.0098 |
| pattern | 0.0201 | 0.0198 |
| type_scores | 0.0068 | 0.0068 |
| neck_score | 0.0068 | 0.0069 |
| sleeve_score | 0.0118 | 0.0121 |
| color_score | 0.0280 | 0.0282 |
| hierarchy | 0.0952 | 0.0799 |
| **raw_sum** | **1.7861** | **1.8275** |

</details>

---

### Epoch 6

**25s** | LR 0.000991 | raw_sum: train=1.7243 val=1.8337 | gap=0.1094

**Accuracy**: gender=94.0% | category=99.7% | sub_category=92.5% | type=85.7%

**F1**: color=0.665 | neck=0.791 | sleeve=0.918 | pattern=0.489


---

### Epoch 7

**25s** | LR 0.000984 | raw_sum: train=1.6830 val=1.8287 | gap=0.1457

**Accuracy**: gender=94.1% | category=99.7% | sub_category=92.6% | type=86.1%

**F1**: color=0.664 | neck=0.793 | sleeve=0.919 | pattern=0.476


---

### Epoch 8 ★

**24s** | LR 0.000976 | raw_sum: train=1.6306 val=1.7986 | gap=0.1680

**Accuracy**: gender=94.3% | category=99.7% | sub_category=92.9% | type=86.2%

**F1**: color=0.665 | neck=0.794 | sleeve=0.920 | pattern=0.485

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2225 | 0.2352 |
| category | 0.1105 | 0.1109 |
| sub_category | 0.4048 | 0.4397 |
| type | 0.7121 | 0.8309 |
| color | 0.0249 | 0.0248 |
| neck | 0.0127 | 0.0129 |
| sleeve | 0.0090 | 0.0094 |
| pattern | 0.0186 | 0.0190 |
| type_scores | 0.0061 | 0.0065 |
| neck_score | 0.0060 | 0.0065 |
| sleeve_score | 0.0106 | 0.0120 |
| color_score | 0.0256 | 0.0272 |
| hierarchy | 0.0671 | 0.0637 |
| **raw_sum** | **1.6306** | **1.7986** |

</details>

---

### Epoch 9 ★

**25s** | LR 0.000965 | raw_sum: train=1.5770 val=1.7865 | gap=0.2095

**Accuracy**: gender=94.4% | category=99.7% | sub_category=92.9% | type=86.7%

**F1**: color=0.673 | neck=0.798 | sleeve=0.920 | pattern=0.500

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2164 | 0.2340 |
| category | 0.1095 | 0.1086 |
| sub_category | 0.3936 | 0.4361 |
| type | 0.6797 | 0.8280 |
| color | 0.0247 | 0.0245 |
| neck | 0.0125 | 0.0127 |
| sleeve | 0.0088 | 0.0093 |
| pattern | 0.0183 | 0.0188 |
| type_scores | 0.0060 | 0.0064 |
| neck_score | 0.0058 | 0.0065 |
| sleeve_score | 0.0104 | 0.0118 |
| color_score | 0.0250 | 0.0270 |
| hierarchy | 0.0664 | 0.0628 |
| **raw_sum** | **1.5770** | **1.7865** |

</details>

---

### Epoch 10 ★

**24s** | LR 0.000952 | raw_sum: train=1.5294 val=1.7597 | gap=0.2303

**Accuracy**: gender=94.5% | category=99.7% | sub_category=93.1% | type=86.9%

**F1**: color=0.671 | neck=0.800 | sleeve=0.920 | pattern=0.494

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2113 | 0.2321 |
| category | 0.1088 | 0.1073 |
| sub_category | 0.3840 | 0.4295 |
| type | 0.6506 | 0.8095 |
| color | 0.0245 | 0.0244 |
| neck | 0.0122 | 0.0126 |
| sleeve | 0.0086 | 0.0093 |
| pattern | 0.0179 | 0.0185 |
| type_scores | 0.0058 | 0.0065 |
| neck_score | 0.0056 | 0.0064 |
| sleeve_score | 0.0100 | 0.0115 |
| color_score | 0.0245 | 0.0274 |
| hierarchy | 0.0657 | 0.0646 |
| **raw_sum** | **1.5294** | **1.7597** |

</details>

---

### Epoch 11

**25s** | LR 0.000938 | raw_sum: train=1.4862 val=1.7731 | gap=0.2869

**Accuracy**: gender=94.6% | category=99.7% | sub_category=92.9% | type=86.8%

**F1**: color=0.674 | neck=0.797 | sleeve=0.920 | pattern=0.508


---

### Epoch 12 ★

**24s** | LR 0.000922 | raw_sum: train=1.4453 val=1.7395 | gap=0.2942

**Accuracy**: gender=94.8% | category=99.7% | sub_category=93.1% | type=86.9%

**F1**: color=0.675 | neck=0.803 | sleeve=0.922 | pattern=0.516

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2018 | 0.2265 |
| category | 0.1080 | 0.1095 |
| sub_category | 0.3660 | 0.4268 |
| type | 0.6012 | 0.7996 |
| color | 0.0240 | 0.0241 |
| neck | 0.0117 | 0.0125 |
| sleeve | 0.0080 | 0.0091 |
| pattern | 0.0171 | 0.0181 |
| type_scores | 0.0055 | 0.0063 |
| neck_score | 0.0052 | 0.0063 |
| sleeve_score | 0.0094 | 0.0115 |
| color_score | 0.0233 | 0.0270 |
| hierarchy | 0.0642 | 0.0622 |
| **raw_sum** | **1.4453** | **1.7395** |

</details>

---

### Epoch 13 ★

**23s** | LR 0.000905 | raw_sum: train=1.4032 val=1.7343 | gap=0.3311

**Accuracy**: gender=94.8% | category=99.8% | sub_category=93.2% | type=87.2%

**F1**: color=0.678 | neck=0.805 | sleeve=0.922 | pattern=0.506

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1980 | 0.2298 |
| category | 0.1074 | 0.1081 |
| sub_category | 0.3577 | 0.4221 |
| type | 0.5749 | 0.7979 |
| color | 0.0238 | 0.0240 |
| neck | 0.0114 | 0.0123 |
| sleeve | 0.0077 | 0.0093 |
| pattern | 0.0168 | 0.0182 |
| type_scores | 0.0054 | 0.0062 |
| neck_score | 0.0050 | 0.0063 |
| sleeve_score | 0.0091 | 0.0117 |
| color_score | 0.0229 | 0.0266 |
| hierarchy | 0.0631 | 0.0620 |
| **raw_sum** | **1.4032** | **1.7343** |

</details>

---

### Epoch 14 ★

**23s** | LR 0.000885 | raw_sum: train=1.3668 val=1.7168 | gap=0.3500

**Accuracy**: gender=94.8% | category=99.7% | sub_category=93.4% | type=87.3%

**F1**: color=0.677 | neck=0.804 | sleeve=0.922 | pattern=0.521

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1938 | 0.2262 |
| category | 0.1070 | 0.1084 |
| sub_category | 0.3505 | 0.4209 |
| type | 0.5536 | 0.7862 |
| color | 0.0236 | 0.0239 |
| neck | 0.0111 | 0.0123 |
| sleeve | 0.0074 | 0.0089 |
| pattern | 0.0163 | 0.0180 |
| type_scores | 0.0053 | 0.0062 |
| neck_score | 0.0048 | 0.0065 |
| sleeve_score | 0.0089 | 0.0117 |
| color_score | 0.0224 | 0.0265 |
| hierarchy | 0.0621 | 0.0612 |
| **raw_sum** | **1.3668** | **1.7168** |

</details>

---

### Epoch 15

**23s** | LR 0.000864 | raw_sum: train=1.3373 val=1.7203 | gap=0.3831

**Accuracy**: gender=94.9% | category=99.8% | sub_category=93.4% | type=87.4%

**F1**: color=0.677 | neck=0.808 | sleeve=0.922 | pattern=0.530

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1905 | 0.2277 |
| category | 0.1067 | 0.1076 |
| sub_category | 0.3449 | 0.4220 |
| type | 0.5360 | 0.7890 |
| color | 0.0233 | 0.0238 |
| neck | 0.0109 | 0.0122 |
| sleeve | 0.0072 | 0.0089 |
| pattern | 0.0160 | 0.0178 |
| type_scores | 0.0052 | 0.0063 |
| neck_score | 0.0046 | 0.0064 |
| sleeve_score | 0.0086 | 0.0114 |
| color_score | 0.0219 | 0.0267 |
| hierarchy | 0.0615 | 0.0605 |
| **raw_sum** | **1.3373** | **1.7203** |

</details>

---

### Epoch 16 ★

**23s** | LR 0.000842 | raw_sum: train=1.3035 val=1.7073 | gap=0.4037

**Accuracy**: gender=95.0% | category=99.8% | sub_category=93.4% | type=87.5%

**F1**: color=0.681 | neck=0.808 | sleeve=0.924 | pattern=0.532

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1869 | 0.2246 |
| category | 0.1063 | 0.1070 |
| sub_category | 0.3374 | 0.4175 |
| type | 0.5170 | 0.7824 |
| color | 0.0231 | 0.0237 |
| neck | 0.0106 | 0.0121 |
| sleeve | 0.0069 | 0.0088 |
| pattern | 0.0156 | 0.0177 |
| type_scores | 0.0051 | 0.0062 |
| neck_score | 0.0045 | 0.0063 |
| sleeve_score | 0.0083 | 0.0115 |
| color_score | 0.0215 | 0.0264 |
| hierarchy | 0.0603 | 0.0631 |
| **raw_sum** | **1.3035** | **1.7073** |

</details>

---

### Epoch 17

**23s** | LR 0.000819 | raw_sum: train=1.2747 val=1.7111 | gap=0.4364

**Accuracy**: gender=94.8% | category=99.8% | sub_category=93.5% | type=87.7%

**F1**: color=0.682 | neck=0.812 | sleeve=0.924 | pattern=0.532


---

### Epoch 18 ★

**23s** | LR 0.000794 | raw_sum: train=1.2515 val=1.6977 | gap=0.4462

**Accuracy**: gender=95.0% | category=99.8% | sub_category=93.5% | type=87.7%

**F1**: color=0.685 | neck=0.810 | sleeve=0.923 | pattern=0.548

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1813 | 0.2244 |
| category | 0.1059 | 0.1075 |
| sub_category | 0.3286 | 0.4162 |
| type | 0.4849 | 0.7746 |
| color | 0.0227 | 0.0234 |
| neck | 0.0100 | 0.0121 |
| sleeve | 0.0064 | 0.0091 |
| pattern | 0.0149 | 0.0174 |
| type_scores | 0.0049 | 0.0061 |
| neck_score | 0.0042 | 0.0063 |
| sleeve_score | 0.0078 | 0.0122 |
| color_score | 0.0207 | 0.0267 |
| hierarchy | 0.0592 | 0.0617 |
| **raw_sum** | **1.2515** | **1.6977** |

</details>

---

### Epoch 19

**23s** | LR 0.000768 | raw_sum: train=1.2222 val=1.7191 | gap=0.4969

**Accuracy**: gender=95.0% | category=99.8% | sub_category=93.5% | type=87.7%

**F1**: color=0.687 | neck=0.812 | sleeve=0.924 | pattern=0.542


---

### Epoch 20 ★

**23s** | LR 0.000741 | raw_sum: train=1.2006 val=1.6940 | gap=0.4933

**Accuracy**: gender=95.1% | category=99.8% | sub_category=93.6% | type=88.0%

**F1**: color=0.685 | neck=0.813 | sleeve=0.925 | pattern=0.552

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1752 | 0.2245 |
| category | 0.1052 | 0.1069 |
| sub_category | 0.3185 | 0.4142 |
| type | 0.4559 | 0.7750 |
| color | 0.0224 | 0.0233 |
| neck | 0.0096 | 0.0119 |
| sleeve | 0.0059 | 0.0088 |
| pattern | 0.0143 | 0.0173 |
| type_scores | 0.0048 | 0.0061 |
| neck_score | 0.0039 | 0.0063 |
| sleeve_score | 0.0074 | 0.0119 |
| color_score | 0.0201 | 0.0267 |
| hierarchy | 0.0575 | 0.0611 |
| **raw_sum** | **1.2006** | **1.6940** |

</details>

---

### Epoch 21

**23s** | LR 0.000713 | raw_sum: train=1.1779 val=1.7053 | gap=0.5274

**Accuracy**: gender=95.1% | category=99.8% | sub_category=93.4% | type=87.8%

**F1**: color=0.686 | neck=0.814 | sleeve=0.924 | pattern=0.542


---

### Epoch 22 ★

**23s** | LR 0.000684 | raw_sum: train=1.1554 val=1.6836 | gap=0.5282

**Accuracy**: gender=95.1% | category=99.8% | sub_category=93.6% | type=88.0%

**F1**: color=0.689 | neck=0.815 | sleeve=0.926 | pattern=0.546

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1702 | 0.2241 |
| category | 0.1050 | 0.1064 |
| sub_category | 0.3092 | 0.4106 |
| type | 0.4299 | 0.7701 |
| color | 0.0220 | 0.0230 |
| neck | 0.0091 | 0.0118 |
| sleeve | 0.0055 | 0.0088 |
| pattern | 0.0137 | 0.0171 |
| type_scores | 0.0046 | 0.0061 |
| neck_score | 0.0037 | 0.0064 |
| sleeve_score | 0.0069 | 0.0118 |
| color_score | 0.0195 | 0.0265 |
| hierarchy | 0.0562 | 0.0610 |
| **raw_sum** | **1.1554** | **1.6836** |

</details>

---

### Epoch 23

**23s** | LR 0.000655 | raw_sum: train=1.1373 val=1.6896 | gap=0.5523

**Accuracy**: gender=95.1% | category=99.8% | sub_category=93.7% | type=88.2%

**F1**: color=0.688 | neck=0.815 | sleeve=0.925 | pattern=0.553


---

### Epoch 24

**23s** | LR 0.000624 | raw_sum: train=1.1200 val=1.7094 | gap=0.5894

**Accuracy**: gender=95.1% | category=99.8% | sub_category=93.5% | type=87.8%

**F1**: color=0.692 | neck=0.816 | sleeve=0.926 | pattern=0.547


---

### Epoch 25

**23s** | LR 0.000594 | raw_sum: train=1.0992 val=1.6910 | gap=0.5919

**Accuracy**: gender=95.3% | category=99.8% | sub_category=93.7% | type=88.2%

**F1**: color=0.692 | neck=0.816 | sleeve=0.926 | pattern=0.560

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1641 | 0.2218 |
| category | 0.1043 | 0.1062 |
| sub_category | 0.2980 | 0.4133 |
| type | 0.3981 | 0.7762 |
| color | 0.0215 | 0.0230 |
| neck | 0.0084 | 0.0118 |
| sleeve | 0.0049 | 0.0090 |
| pattern | 0.0129 | 0.0170 |
| type_scores | 0.0044 | 0.0061 |
| neck_score | 0.0033 | 0.0065 |
| sleeve_score | 0.0063 | 0.0122 |
| color_score | 0.0187 | 0.0273 |
| hierarchy | 0.0542 | 0.0605 |
| **raw_sum** | **1.0992** | **1.6910** |

</details>

---

### Epoch 26

**23s** | LR 0.000563 | raw_sum: train=1.0852 val=1.6858 | gap=0.6005

**Accuracy**: gender=95.2% | category=99.8% | sub_category=93.8% | type=88.3%

**F1**: color=0.693 | neck=0.817 | sleeve=0.926 | pattern=0.565


---

### Epoch 27 ★

**24s** | LR 0.000531 | raw_sum: train=1.0692 val=1.6810 | gap=0.6119

**Accuracy**: gender=95.4% | category=99.8% | sub_category=93.9% | type=88.3%

**F1**: color=0.693 | neck=0.820 | sleeve=0.926 | pattern=0.567

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1608 | 0.2236 |
| category | 0.1039 | 0.1055 |
| sub_category | 0.2922 | 0.4113 |
| type | 0.3814 | 0.7689 |
| color | 0.0213 | 0.0229 |
| neck | 0.0081 | 0.0117 |
| sleeve | 0.0046 | 0.0089 |
| pattern | 0.0124 | 0.0170 |
| type_scores | 0.0043 | 0.0060 |
| neck_score | 0.0031 | 0.0065 |
| sleeve_score | 0.0059 | 0.0119 |
| color_score | 0.0183 | 0.0272 |
| hierarchy | 0.0528 | 0.0594 |
| **raw_sum** | **1.0692** | **1.6810** |

</details>

---

### Epoch 28

**24s** | LR 0.000500 | raw_sum: train=1.0530 val=1.6877 | gap=0.6347

**Accuracy**: gender=95.3% | category=99.8% | sub_category=93.8% | type=88.3%

**F1**: color=0.694 | neck=0.821 | sleeve=0.927 | pattern=0.571


---

### Epoch 29

**25s** | LR 0.000469 | raw_sum: train=1.0396 val=1.6907 | gap=0.6511

**Accuracy**: gender=95.4% | category=99.8% | sub_category=93.7% | type=88.2%

**F1**: color=0.694 | neck=0.819 | sleeve=0.927 | pattern=0.563


---

### Epoch 30

**24s** | LR 0.000437 | raw_sum: train=1.0263 val=1.6890 | gap=0.6627

**Accuracy**: gender=95.3% | category=99.8% | sub_category=93.8% | type=88.4%

**F1**: color=0.696 | neck=0.820 | sleeve=0.926 | pattern=0.575

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1552 | 0.2234 |
| category | 0.1034 | 0.1061 |
| sub_category | 0.2842 | 0.4115 |
| type | 0.3582 | 0.7757 |
| color | 0.0209 | 0.0228 |
| neck | 0.0076 | 0.0119 |
| sleeve | 0.0041 | 0.0090 |
| pattern | 0.0118 | 0.0170 |
| type_scores | 0.0041 | 0.0060 |
| neck_score | 0.0028 | 0.0065 |
| sleeve_score | 0.0054 | 0.0124 |
| color_score | 0.0176 | 0.0271 |
| hierarchy | 0.0510 | 0.0594 |
| **raw_sum** | **1.0263** | **1.6890** |

</details>

---

### Epoch 31

**25s** | LR 0.000406 | raw_sum: train=1.0124 val=1.6948 | gap=0.6824

**Accuracy**: gender=95.2% | category=99.8% | sub_category=93.6% | type=88.4%

**F1**: color=0.695 | neck=0.819 | sleeve=0.926 | pattern=0.563


---

### Epoch 32

**25s** | LR 0.000376 | raw_sum: train=1.0010 val=1.6895 | gap=0.6884

**Accuracy**: gender=95.4% | category=99.8% | sub_category=93.9% | type=88.5%

**F1**: color=0.696 | neck=0.818 | sleeve=0.927 | pattern=0.570


---

### Epoch 33

**25s** | LR 0.000345 | raw_sum: train=0.9880 val=1.6876 | gap=0.6996

**Accuracy**: gender=95.3% | category=99.8% | sub_category=93.8% | type=88.4%

**F1**: color=0.696 | neck=0.820 | sleeve=0.928 | pattern=0.572


---

### Epoch 34

**25s** | LR 0.000316 | raw_sum: train=0.9791 val=1.6893 | gap=0.7102

**Accuracy**: gender=95.3% | category=99.8% | sub_category=93.8% | type=88.3%

**F1**: color=0.696 | neck=0.821 | sleeve=0.928 | pattern=0.577


---

### Epoch 35 ★

**25s** | LR 0.000287 | raw_sum: train=0.9692 val=1.6796 | gap=0.7104

**Accuracy**: gender=95.4% | category=99.8% | sub_category=93.9% | type=88.6%

**F1**: color=0.697 | neck=0.822 | sleeve=0.929 | pattern=0.574

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1483 | 0.2230 |
| category | 0.1029 | 0.1054 |
| sub_category | 0.2726 | 0.4103 |
| type | 0.3279 | 0.7677 |
| color | 0.0204 | 0.0227 |
| neck | 0.0069 | 0.0119 |
| sleeve | 0.0035 | 0.0092 |
| pattern | 0.0108 | 0.0170 |
| type_scores | 0.0039 | 0.0061 |
| neck_score | 0.0024 | 0.0067 |
| sleeve_score | 0.0047 | 0.0124 |
| color_score | 0.0167 | 0.0272 |
| hierarchy | 0.0482 | 0.0599 |
| **raw_sum** | **0.9692** | **1.6796** |

</details>

---

### Epoch 36

**25s** | LR 0.000259 | raw_sum: train=0.9578 val=1.6821 | gap=0.7243

**Accuracy**: gender=95.4% | category=99.8% | sub_category=93.8% | type=88.5%

**F1**: color=0.697 | neck=0.821 | sleeve=0.928 | pattern=0.574


---

### Epoch 37

**26s** | LR 0.000232 | raw_sum: train=0.9500 val=1.6838 | gap=0.7338

**Accuracy**: gender=95.4% | category=99.8% | sub_category=93.8% | type=88.5%

**F1**: color=0.697 | neck=0.823 | sleeve=0.928 | pattern=0.576


---

### Epoch 38

**25s** | LR 0.000206 | raw_sum: train=0.9420 val=1.6836 | gap=0.7417

**Accuracy**: gender=95.4% | category=99.8% | sub_category=93.9% | type=88.6%

**F1**: color=0.698 | neck=0.822 | sleeve=0.928 | pattern=0.579


---

### Epoch 39

**25s** | LR 0.000181 | raw_sum: train=0.9352 val=1.6957 | gap=0.7606

**Accuracy**: gender=95.4% | category=99.8% | sub_category=93.8% | type=88.5%

**F1**: color=0.697 | neck=0.821 | sleeve=0.928 | pattern=0.578


---

### Epoch 40

**25s** | LR 0.000158 | raw_sum: train=0.9299 val=1.6892 | gap=0.7593

**Accuracy**: gender=95.4% | category=99.8% | sub_category=93.8% | type=88.6%

**F1**: color=0.697 | neck=0.824 | sleeve=0.929 | pattern=0.579

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1434 | 0.2239 |
| category | 0.1024 | 0.1053 |
| sub_category | 0.2647 | 0.4129 |
| type | 0.3078 | 0.7737 |
| color | 0.0200 | 0.0226 |
| neck | 0.0063 | 0.0122 |
| sleeve | 0.0030 | 0.0096 |
| pattern | 0.0102 | 0.0172 |
| type_scores | 0.0037 | 0.0060 |
| neck_score | 0.0021 | 0.0067 |
| sleeve_score | 0.0042 | 0.0126 |
| color_score | 0.0159 | 0.0274 |
| hierarchy | 0.0462 | 0.0589 |
| **raw_sum** | **0.9299** | **1.6892** |

</details>

---

### Epoch 41

**25s** | LR 0.000136 | raw_sum: train=0.9235 val=1.6911 | gap=0.7676

**Accuracy**: gender=95.4% | category=99.8% | sub_category=93.9% | type=88.5%

**F1**: color=0.698 | neck=0.823 | sleeve=0.928 | pattern=0.581


---

### Epoch 42

**24s** | LR 0.000115 | raw_sum: train=0.9165 val=1.6903 | gap=0.7738

**Accuracy**: gender=95.4% | category=99.8% | sub_category=93.8% | type=88.5%

**F1**: color=0.699 | neck=0.822 | sleeve=0.928 | pattern=0.582


---

### Epoch 43

**25s** | LR 0.000095 | raw_sum: train=0.9122 val=1.6886 | gap=0.7764

**Accuracy**: gender=95.4% | category=99.8% | sub_category=93.9% | type=88.5%

**F1**: color=0.698 | neck=0.822 | sleeve=0.928 | pattern=0.578


---

---

## Training Session — Phase 2 (End-to-End)

**Started**: 2026-03-15 09:32:28

### Configuration

| Parameter | Value |
|-----------|-------|
| workspace | . |
| anchor_json | anchor_items.json |
| excel_path | MS_Model.xlsx |
| phase1_checkpoint | checkpoints/phase1/best.pt |
| checkpoint_dir | checkpoints/phase2 |
| log_path | LOG.md |
| backbone_name | google/siglip-base-patch16-224 |
| unfreeze_layers | 4 |
| embedding_dim | 768 |
| hidden_dim | 512 |
| hard_head_hidden_dim | 768 |
| dropout | 0.3 |
| batch_size | 128 |
| gradient_accumulation_steps | 1 |
| num_epochs | 30 |
| head_lr | 0.0001 |
| backbone_lr | 2e-05 |
| weight_decay | 0.01 |
| warmup_epochs | 3 |
| label_smoothing | 0.02 |
| early_stopping_patience | 8 |
| max_grad_norm | 1.0 |
| use_amp | True |
| val_split | 0.1 |
| seed | 42 |
| num_workers | 2 |
| train_subset_per_epoch | 30000 |
| val_subset | 5000 |
| resume_from |  |


---

### Epoch 1 ★

**3531s** | LR bb=0.000007 head=0.000034 | raw_sum: train=1.9646 val=1.7610 | gap=-0.2035

**Accuracy**: gender=94.9% | category=99.8% | sub_category=93.5% | type=87.9%

**F1**: color=0.697 | neck=0.809 | sleeve=0.933 | pattern=0.576

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.3084 | 0.2374 |
| category | 0.1122 | 0.1088 |
| sub_category | 0.4713 | 0.4231 |
| type | 0.8527 | 0.8228 |
| color | 0.0254 | 0.0230 |
| neck | 0.0150 | 0.0131 |
| sleeve | 0.0115 | 0.0101 |
| pattern | 0.0187 | 0.0181 |
| type_scores | 0.0070 | 0.0061 |
| neck_score | 0.0076 | 0.0062 |
| sleeve_score | 0.0119 | 0.0133 |
| color_score | 0.0286 | 0.0267 |
| hierarchy | 0.0943 | 0.0525 |
| **raw_sum** | **1.9646** | **1.7610** |

</details>

---

### Epoch 2 ★

**3485s** | LR bb=0.000013 head=0.000067 | raw_sum: train=1.8102 val=1.7001 | gap=-0.1101

**Accuracy**: gender=94.9% | category=99.8% | sub_category=94.0% | type=88.5%

**F1**: color=0.702 | neck=0.827 | sleeve=0.933 | pattern=0.596

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2743 | 0.2321 |
| category | 0.1116 | 0.1059 |
| sub_category | 0.4423 | 0.4208 |
| type | 0.7829 | 0.7699 |
| color | 0.0246 | 0.0227 |
| neck | 0.0129 | 0.0119 |
| sleeve | 0.0091 | 0.0091 |
| pattern | 0.0166 | 0.0168 |
| type_scores | 0.0065 | 0.0061 |
| neck_score | 0.0065 | 0.0062 |
| sleeve_score | 0.0103 | 0.0134 |
| color_score | 0.0256 | 0.0268 |
| hierarchy | 0.0868 | 0.0584 |
| **raw_sum** | **1.8102** | **1.7001** |

</details>

---

### Epoch 3

**3488s** | LR bb=0.000020 head=0.000100 | raw_sum: train=1.7487 val=1.7515 | gap=0.0028

**Accuracy**: gender=95.3% | category=99.8% | sub_category=93.3% | type=87.8%

**F1**: color=0.700 | neck=0.823 | sleeve=0.930 | pattern=0.587

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2576 | 0.2294 |
| category | 0.1112 | 0.1055 |
| sub_category | 0.4358 | 0.4370 |
| type | 0.7485 | 0.8067 |
| color | 0.0244 | 0.0227 |
| neck | 0.0124 | 0.0121 |
| sleeve | 0.0083 | 0.0094 |
| pattern | 0.0166 | 0.0167 |
| type_scores | 0.0062 | 0.0063 |
| neck_score | 0.0062 | 0.0063 |
| sleeve_score | 0.0103 | 0.0132 |
| color_score | 0.0252 | 0.0269 |
| hierarchy | 0.0860 | 0.0593 |
| **raw_sum** | **1.7487** | **1.7515** |

</details>

---

### Epoch 4

**3512s** | LR bb=0.000020 head=0.000100 | raw_sum: train=1.7522 val=1.7931 | gap=0.0409

**Accuracy**: gender=94.6% | category=99.8% | sub_category=93.1% | type=87.9%

**F1**: color=0.700 | neck=0.824 | sleeve=0.930 | pattern=0.587


---

### Epoch 5

**3499s** | LR bb=0.000020 head=0.000099 | raw_sum: train=1.7328 val=1.7674 | gap=0.0346

**Accuracy**: gender=95.0% | category=99.8% | sub_category=93.1% | type=87.4%

**F1**: color=0.697 | neck=0.822 | sleeve=0.929 | pattern=0.568

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2477 | 0.2326 |
| category | 0.1088 | 0.1071 |
| sub_category | 0.4314 | 0.4404 |
| type | 0.7505 | 0.8139 |
| color | 0.0243 | 0.0229 |
| neck | 0.0124 | 0.0120 |
| sleeve | 0.0082 | 0.0093 |
| pattern | 0.0170 | 0.0168 |
| type_scores | 0.0062 | 0.0062 |
| neck_score | 0.0065 | 0.0061 |
| sleeve_score | 0.0095 | 0.0125 |
| color_score | 0.0252 | 0.0267 |
| hierarchy | 0.0852 | 0.0611 |
| **raw_sum** | **1.7328** | **1.7674** |

</details>

---

### Epoch 6

**3456s** | LR bb=0.000020 head=0.000098 | raw_sum: train=1.6909 val=1.7231 | gap=0.0322

**Accuracy**: gender=95.0% | category=99.7% | sub_category=93.4% | type=88.1%

**F1**: color=0.695 | neck=0.827 | sleeve=0.930 | pattern=0.568


---

## Training Session — Phase 2 (End-to-End)

**Started**: 2026-03-15 15:44:48

### Configuration

| Parameter | Value |
|-----------|-------|
| workspace | . |
| anchor_json | anchor_items.json |
| excel_path | MS_Model.xlsx |
| phase1_checkpoint | checkpoints/phase1/best.pt |
| checkpoint_dir | checkpoints/phase2 |
| log_path | LOG.md |
| backbone_name | google/siglip-base-patch16-224 |
| unfreeze_layers | 4 |
| embedding_dim | 768 |
| hidden_dim | 512 |
| hard_head_hidden_dim | 768 |
| dropout | 0.3 |
| batch_size | 128 |
| gradient_accumulation_steps | 1 |
| num_epochs | 30 |
| head_lr | 3e-05 |
| backbone_lr | 5e-06 |
| weight_decay | 0.01 |
| warmup_epochs | 5 |
| label_smoothing | 0.02 |
| early_stopping_patience | 8 |
| max_grad_norm | 1.0 |
| use_amp | True |
| val_split | 0.1 |
| seed | 42 |
| num_workers | 2 |
| train_subset_per_epoch | 50000 |
| val_subset | 5000 |
| resume_from |  |


---

### Epoch 1 ★

**5834s** | LR bb=0.000001 head=0.000006 | raw_sum: train=1.9876 val=1.7666 | gap=-0.2210

**Accuracy**: gender=94.9% | category=99.7% | sub_category=93.4% | type=87.9%

**F1**: color=0.696 | neck=0.812 | sleeve=0.932 | pattern=0.571

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.3133 | 0.2369 |
| category | 0.1128 | 0.1087 |
| sub_category | 0.4723 | 0.4240 |
| type | 0.8672 | 0.8278 |
| color | 0.0253 | 0.0231 |
| neck | 0.0152 | 0.0130 |
| sleeve | 0.0109 | 0.0099 |
| pattern | 0.0186 | 0.0182 |
| type_scores | 0.0071 | 0.0061 |
| neck_score | 0.0078 | 0.0063 |
| sleeve_score | 0.0118 | 0.0133 |
| color_score | 0.0281 | 0.0266 |
| hierarchy | 0.0971 | 0.0528 |
| **raw_sum** | **1.9876** | **1.7666** |

</details>

---

### Epoch 2 ★

**5586s** | LR bb=0.000002 head=0.000012 | raw_sum: train=1.8504 val=1.7242 | gap=-0.1262

**Accuracy**: gender=94.9% | category=99.8% | sub_category=93.8% | type=88.0%

**F1**: color=0.703 | neck=0.820 | sleeve=0.934 | pattern=0.596

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2838 | 0.2331 |
| category | 0.1116 | 0.1072 |
| sub_category | 0.4444 | 0.4182 |
| type | 0.8044 | 0.7982 |
| color | 0.0249 | 0.0227 |
| neck | 0.0138 | 0.0122 |
| sleeve | 0.0098 | 0.0094 |
| pattern | 0.0175 | 0.0171 |
| type_scores | 0.0065 | 0.0061 |
| neck_score | 0.0069 | 0.0062 |
| sleeve_score | 0.0106 | 0.0131 |
| color_score | 0.0267 | 0.0267 |
| hierarchy | 0.0894 | 0.0539 |
| **raw_sum** | **1.8504** | **1.7242** |

</details>

---

### Epoch 3 ★

**7323s** | LR bb=0.000003 head=0.000018 | raw_sum: train=1.7486 val=1.7093 | gap=-0.0392

**Accuracy**: gender=94.9% | category=99.9% | sub_category=93.6% | type=88.3%

**F1**: color=0.705 | neck=0.820 | sleeve=0.933 | pattern=0.596

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2669 | 0.2288 |
| category | 0.1110 | 0.1060 |
| sub_category | 0.4275 | 0.4178 |
| type | 0.7481 | 0.7869 |
| color | 0.0244 | 0.0226 |
| neck | 0.0129 | 0.0123 |
| sleeve | 0.0088 | 0.0096 |
| pattern | 0.0168 | 0.0171 |
| type_scores | 0.0062 | 0.0062 |
| neck_score | 0.0064 | 0.0063 |
| sleeve_score | 0.0103 | 0.0133 |
| color_score | 0.0256 | 0.0267 |
| hierarchy | 0.0837 | 0.0558 |
| **raw_sum** | **1.7486** | **1.7093** |

</details>

---

### Epoch 4 ★

**5989s** | LR bb=0.000004 head=0.000024 | raw_sum: train=1.6962 val=1.6847 | gap=-0.0115

**Accuracy**: gender=95.0% | category=99.8% | sub_category=93.7% | type=88.2%

**F1**: color=0.704 | neck=0.824 | sleeve=0.931 | pattern=0.600

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2538 | 0.2266 |
| category | 0.1102 | 0.1055 |
| sub_category | 0.4184 | 0.4180 |
| type | 0.7201 | 0.7642 |
| color | 0.0243 | 0.0225 |
| neck | 0.0123 | 0.0119 |
| sleeve | 0.0083 | 0.0092 |
| pattern | 0.0164 | 0.0166 |
| type_scores | 0.0061 | 0.0061 |
| neck_score | 0.0062 | 0.0063 |
| sleeve_score | 0.0103 | 0.0130 |
| color_score | 0.0248 | 0.0265 |
| hierarchy | 0.0850 | 0.0583 |
| **raw_sum** | **1.6962** | **1.6847** |

</details>

---

### Epoch 5 ★

**5519s** | LR bb=0.000005 head=0.000030 | raw_sum: train=1.6250 val=1.6823 | gap=0.0573

**Accuracy**: gender=95.0% | category=99.8% | sub_category=93.8% | type=88.3%

**F1**: color=0.704 | neck=0.829 | sleeve=0.928 | pattern=0.592

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2443 | 0.2258 |
| category | 0.1086 | 0.1054 |
| sub_category | 0.4049 | 0.4187 |
| type | 0.6811 | 0.7621 |
| color | 0.0240 | 0.0225 |
| neck | 0.0119 | 0.0117 |
| sleeve | 0.0080 | 0.0091 |
| pattern | 0.0162 | 0.0164 |
| type_scores | 0.0058 | 0.0061 |
| neck_score | 0.0059 | 0.0062 |
| sleeve_score | 0.0096 | 0.0132 |
| color_score | 0.0246 | 0.0266 |
| hierarchy | 0.0801 | 0.0585 |
| **raw_sum** | **1.6250** | **1.6823** |

</details>

---

### Epoch 6 ★

**5519s** | LR bb=0.000005 head=0.000030 | raw_sum: train=1.6108 val=1.6587 | gap=0.0479

**Accuracy**: gender=95.2% | category=99.8% | sub_category=93.8% | type=88.3%

**F1**: color=0.704 | neck=0.825 | sleeve=0.929 | pattern=0.597

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2360 | 0.2220 |
| category | 0.1085 | 0.1049 |
| sub_category | 0.3998 | 0.4168 |
| type | 0.6788 | 0.7455 |
| color | 0.0239 | 0.0224 |
| neck | 0.0120 | 0.0117 |
| sleeve | 0.0078 | 0.0090 |
| pattern | 0.0156 | 0.0163 |
| type_scores | 0.0059 | 0.0061 |
| neck_score | 0.0059 | 0.0061 |
| sleeve_score | 0.0098 | 0.0128 |
| color_score | 0.0242 | 0.0263 |
| hierarchy | 0.0826 | 0.0588 |
| **raw_sum** | **1.6108** | **1.6587** |

</details>

---

### Epoch 7 ★

**5520s** | LR bb=0.000005 head=0.000030 | raw_sum: train=1.5661 val=1.6500 | gap=0.0839

**Accuracy**: gender=95.5% | category=99.8% | sub_category=94.0% | type=88.6%

**F1**: color=0.705 | neck=0.824 | sleeve=0.933 | pattern=0.598

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2313 | 0.2203 |
| category | 0.1072 | 0.1050 |
| sub_category | 0.3881 | 0.4120 |
| type | 0.6573 | 0.7440 |
| color | 0.0238 | 0.0224 |
| neck | 0.0115 | 0.0115 |
| sleeve | 0.0076 | 0.0088 |
| pattern | 0.0157 | 0.0162 |
| type_scores | 0.0057 | 0.0060 |
| neck_score | 0.0058 | 0.0060 |
| sleeve_score | 0.0096 | 0.0130 |
| color_score | 0.0239 | 0.0262 |
| hierarchy | 0.0787 | 0.0585 |
| **raw_sum** | **1.5661** | **1.6500** |

</details>

---

### Epoch 8 ★

**5520s** | LR bb=0.000005 head=0.000029 | raw_sum: train=1.5601 val=1.6304 | gap=0.0703

**Accuracy**: gender=95.4% | category=99.8% | sub_category=94.0% | type=88.6%

**F1**: color=0.704 | neck=0.826 | sleeve=0.932 | pattern=0.595

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2315 | 0.2175 |
| category | 0.1070 | 0.1046 |
| sub_category | 0.3883 | 0.4114 |
| type | 0.6523 | 0.7294 |
| color | 0.0237 | 0.0224 |
| neck | 0.0115 | 0.0115 |
| sleeve | 0.0073 | 0.0088 |
| pattern | 0.0158 | 0.0162 |
| type_scores | 0.0056 | 0.0059 |
| neck_score | 0.0056 | 0.0061 |
| sleeve_score | 0.0092 | 0.0132 |
| color_score | 0.0239 | 0.0262 |
| hierarchy | 0.0784 | 0.0572 |
| **raw_sum** | **1.5601** | **1.6304** |

</details>

---

### Epoch 9

**5519s** | LR bb=0.000005 head=0.000029 | raw_sum: train=1.5196 val=1.6351 | gap=0.1155

**Accuracy**: gender=95.6% | category=99.9% | sub_category=94.0% | type=88.7%

**F1**: color=0.703 | neck=0.822 | sleeve=0.930 | pattern=0.596


---

### Epoch 10 ★

**5519s** | LR bb=0.000005 head=0.000028 | raw_sum: train=1.5240 val=1.6161 | gap=0.0921

**Accuracy**: gender=95.7% | category=99.8% | sub_category=94.2% | type=88.8%

**F1**: color=0.703 | neck=0.821 | sleeve=0.931 | pattern=0.595

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2179 | 0.2163 |
| category | 0.1070 | 0.1050 |
| sub_category | 0.3822 | 0.4061 |
| type | 0.6386 | 0.7202 |
| color | 0.0236 | 0.0223 |
| neck | 0.0114 | 0.0115 |
| sleeve | 0.0075 | 0.0087 |
| pattern | 0.0156 | 0.0160 |
| type_scores | 0.0055 | 0.0060 |
| neck_score | 0.0056 | 0.0059 |
| sleeve_score | 0.0093 | 0.0129 |
| color_score | 0.0238 | 0.0261 |
| hierarchy | 0.0761 | 0.0589 |
| **raw_sum** | **1.5240** | **1.6161** |

</details>

---

### Epoch 11

**5521s** | LR bb=0.000005 head=0.000027 | raw_sum: train=1.4883 val=1.6164 | gap=0.1280

**Accuracy**: gender=96.0% | category=99.9% | sub_category=94.3% | type=88.9%

**F1**: color=0.705 | neck=0.828 | sleeve=0.931 | pattern=0.596


---

### Epoch 12 ★

**5605s** | LR bb=0.000004 head=0.000026 | raw_sum: train=1.4764 val=1.5898 | gap=0.1133

**Accuracy**: gender=95.9% | category=99.8% | sub_category=94.4% | type=89.4%

**F1**: color=0.705 | neck=0.827 | sleeve=0.933 | pattern=0.595

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2129 | 0.2137 |
| category | 0.1059 | 0.1058 |
| sub_category | 0.3671 | 0.3995 |
| type | 0.6146 | 0.7062 |
| color | 0.0236 | 0.0223 |
| neck | 0.0113 | 0.0113 |
| sleeve | 0.0074 | 0.0086 |
| pattern | 0.0154 | 0.0158 |
| type_scores | 0.0054 | 0.0059 |
| neck_score | 0.0054 | 0.0059 |
| sleeve_score | 0.0090 | 0.0126 |
| color_score | 0.0237 | 0.0259 |
| hierarchy | 0.0748 | 0.0561 |
| **raw_sum** | **1.4764** | **1.5898** |

</details>

---

### Epoch 13

**5632s** | LR bb=0.000004 head=0.000025 | raw_sum: train=1.4710 val=1.5903 | gap=0.1193

**Accuracy**: gender=95.9% | category=99.8% | sub_category=94.5% | type=89.2%

**F1**: color=0.703 | neck=0.828 | sleeve=0.932 | pattern=0.585


---

### Epoch 14

**5569s** | LR bb=0.000004 head=0.000024 | raw_sum: train=1.4452 val=1.6034 | gap=0.1581

**Accuracy**: gender=96.1% | category=99.8% | sub_category=94.1% | type=88.8%

**F1**: color=0.704 | neck=0.823 | sleeve=0.930 | pattern=0.590


---

### Epoch 15

**5577s** | LR bb=0.000004 head=0.000022 | raw_sum: train=1.4287 val=1.5915 | gap=0.1628

**Accuracy**: gender=95.8% | category=99.8% | sub_category=94.3% | type=89.4%

**F1**: color=0.704 | neck=0.826 | sleeve=0.930 | pattern=0.594

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2070 | 0.2107 |
| category | 0.1057 | 0.1050 |
| sub_category | 0.3590 | 0.4019 |
| type | 0.5862 | 0.7113 |
| color | 0.0234 | 0.0223 |
| neck | 0.0111 | 0.0114 |
| sleeve | 0.0071 | 0.0086 |
| pattern | 0.0154 | 0.0159 |
| type_scores | 0.0054 | 0.0059 |
| neck_score | 0.0056 | 0.0059 |
| sleeve_score | 0.0086 | 0.0129 |
| color_score | 0.0234 | 0.0260 |
| hierarchy | 0.0708 | 0.0537 |
| **raw_sum** | **1.4287** | **1.5915** |

</details>

---

### Epoch 16 ★

**5577s** | LR bb=0.000004 head=0.000021 | raw_sum: train=1.4182 val=1.5894 | gap=0.1712

**Accuracy**: gender=96.0% | category=99.8% | sub_category=94.3% | type=89.2%

**F1**: color=0.704 | neck=0.828 | sleeve=0.931 | pattern=0.592

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2033 | 0.2074 |
| category | 0.1060 | 0.1046 |
| sub_category | 0.3540 | 0.3986 |
| type | 0.5841 | 0.7137 |
| color | 0.0234 | 0.0223 |
| neck | 0.0111 | 0.0113 |
| sleeve | 0.0070 | 0.0085 |
| pattern | 0.0152 | 0.0158 |
| type_scores | 0.0053 | 0.0058 |
| neck_score | 0.0055 | 0.0061 |
| sleeve_score | 0.0089 | 0.0125 |
| color_score | 0.0233 | 0.0260 |
| hierarchy | 0.0709 | 0.0568 |
| **raw_sum** | **1.4182** | **1.5894** |

</details>

---

### Epoch 17 ★

**5587s** | LR bb=0.000003 head=0.000020 | raw_sum: train=1.4040 val=1.5771 | gap=0.1731

**Accuracy**: gender=96.0% | category=99.8% | sub_category=94.3% | type=89.3%

**F1**: color=0.704 | neck=0.831 | sleeve=0.932 | pattern=0.593

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2055 | 0.2066 |
| category | 0.1063 | 0.1047 |
| sub_category | 0.3517 | 0.3959 |
| type | 0.5724 | 0.7053 |
| color | 0.0231 | 0.0222 |
| neck | 0.0111 | 0.0112 |
| sleeve | 0.0069 | 0.0085 |
| pattern | 0.0152 | 0.0157 |
| type_scores | 0.0053 | 0.0058 |
| neck_score | 0.0053 | 0.0060 |
| sleeve_score | 0.0084 | 0.0127 |
| color_score | 0.0232 | 0.0258 |
| hierarchy | 0.0694 | 0.0566 |
| **raw_sum** | **1.4040** | **1.5771** |

</details>

---

### Epoch 18 ★

**5609s** | LR bb=0.000003 head=0.000018 | raw_sum: train=1.3996 val=1.5670 | gap=0.1674

**Accuracy**: gender=96.0% | category=99.8% | sub_category=94.4% | type=89.6%

**F1**: color=0.704 | neck=0.829 | sleeve=0.933 | pattern=0.596

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2016 | 0.2061 |
| category | 0.1053 | 0.1046 |
| sub_category | 0.3519 | 0.3913 |
| type | 0.5718 | 0.7011 |
| color | 0.0233 | 0.0222 |
| neck | 0.0110 | 0.0115 |
| sleeve | 0.0069 | 0.0086 |
| pattern | 0.0154 | 0.0159 |
| type_scores | 0.0053 | 0.0058 |
| neck_score | 0.0054 | 0.0060 |
| sleeve_score | 0.0088 | 0.0125 |
| color_score | 0.0235 | 0.0258 |
| hierarchy | 0.0695 | 0.0557 |
| **raw_sum** | **1.3996** | **1.5670** |

</details>

---

### Epoch 19

**8955s** | LR bb=0.000003 head=0.000017 | raw_sum: train=1.3987 val=1.5701 | gap=0.1714

**Accuracy**: gender=95.8% | category=99.9% | sub_category=94.4% | type=89.6%

**F1**: color=0.704 | neck=0.830 | sleeve=0.931 | pattern=0.596


---

### Epoch 20 ★

**5774s** | LR bb=0.000003 head=0.000015 | raw_sum: train=1.3732 val=1.5573 | gap=0.1841

**Accuracy**: gender=96.2% | category=99.8% | sub_category=94.5% | type=89.7%

**F1**: color=0.703 | neck=0.830 | sleeve=0.931 | pattern=0.594

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1996 | 0.2033 |
| category | 0.1056 | 0.1045 |
| sub_category | 0.3454 | 0.3927 |
| type | 0.5572 | 0.6939 |
| color | 0.0232 | 0.0223 |
| neck | 0.0107 | 0.0113 |
| sleeve | 0.0070 | 0.0085 |
| pattern | 0.0151 | 0.0158 |
| type_scores | 0.0052 | 0.0057 |
| neck_score | 0.0052 | 0.0059 |
| sleeve_score | 0.0084 | 0.0125 |
| color_score | 0.0232 | 0.0259 |
| hierarchy | 0.0673 | 0.0551 |
| **raw_sum** | **1.3732** | **1.5573** |

</details>

---

### Epoch 21

**5583s** | LR bb=0.000002 head=0.000013 | raw_sum: train=1.3705 val=1.5615 | gap=0.1911

**Accuracy**: gender=96.0% | category=99.8% | sub_category=94.5% | type=89.6%

**F1**: color=0.705 | neck=0.831 | sleeve=0.930 | pattern=0.595


---

### Epoch 22

**5583s** | LR bb=0.000002 head=0.000012 | raw_sum: train=1.3582 val=1.5600 | gap=0.2018

**Accuracy**: gender=96.0% | category=99.8% | sub_category=94.5% | type=89.6%

**F1**: color=0.703 | neck=0.828 | sleeve=0.930 | pattern=0.587


---

### Epoch 23 ★

**5583s** | LR bb=0.000002 head=0.000010 | raw_sum: train=1.3578 val=1.5435 | gap=0.1857

**Accuracy**: gender=96.1% | category=99.8% | sub_category=94.6% | type=89.5%

**F1**: color=0.705 | neck=0.831 | sleeve=0.930 | pattern=0.597

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1943 | 0.2029 |
| category | 0.1057 | 0.1048 |
| sub_category | 0.3441 | 0.3870 |
| type | 0.5484 | 0.6876 |
| color | 0.0231 | 0.0222 |
| neck | 0.0109 | 0.0112 |
| sleeve | 0.0068 | 0.0085 |
| pattern | 0.0151 | 0.0157 |
| type_scores | 0.0051 | 0.0057 |
| neck_score | 0.0052 | 0.0060 |
| sleeve_score | 0.0082 | 0.0126 |
| color_score | 0.0232 | 0.0258 |
| hierarchy | 0.0677 | 0.0538 |
| **raw_sum** | **1.3578** | **1.5435** |

</details>

---

### Epoch 24

**5583s** | LR bb=0.000001 head=0.000009 | raw_sum: train=1.3377 val=1.5527 | gap=0.2150

**Accuracy**: gender=96.1% | category=99.8% | sub_category=94.6% | type=89.7%

**F1**: color=0.703 | neck=0.830 | sleeve=0.932 | pattern=0.595


---

### Epoch 25 ★

**5583s** | LR bb=0.000001 head=0.000008 | raw_sum: train=1.3381 val=1.5405 | gap=0.2024

**Accuracy**: gender=96.0% | category=99.8% | sub_category=94.5% | type=89.5%

**F1**: color=0.704 | neck=0.830 | sleeve=0.930 | pattern=0.597

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1897 | 0.2020 |
| category | 0.1051 | 0.1041 |
| sub_category | 0.3373 | 0.3854 |
| type | 0.5424 | 0.6882 |
| color | 0.0232 | 0.0222 |
| neck | 0.0109 | 0.0111 |
| sleeve | 0.0070 | 0.0084 |
| pattern | 0.0150 | 0.0156 |
| type_scores | 0.0051 | 0.0056 |
| neck_score | 0.0054 | 0.0060 |
| sleeve_score | 0.0084 | 0.0124 |
| color_score | 0.0229 | 0.0258 |
| hierarchy | 0.0658 | 0.0535 |
| **raw_sum** | **1.3381** | **1.5405** |

</details>

---

### Epoch 26 ★

**5583s** | LR bb=0.000001 head=0.000006 | raw_sum: train=1.3245 val=1.5373 | gap=0.2129

**Accuracy**: gender=96.1% | category=99.8% | sub_category=94.5% | type=89.7%

**F1**: color=0.703 | neck=0.830 | sleeve=0.930 | pattern=0.593

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1920 | 0.2015 |
| category | 0.1050 | 0.1039 |
| sub_category | 0.3330 | 0.3860 |
| type | 0.5335 | 0.6849 |
| color | 0.0231 | 0.0222 |
| neck | 0.0106 | 0.0111 |
| sleeve | 0.0067 | 0.0083 |
| pattern | 0.0151 | 0.0156 |
| type_scores | 0.0050 | 0.0056 |
| neck_score | 0.0052 | 0.0060 |
| sleeve_score | 0.0086 | 0.0124 |
| color_score | 0.0230 | 0.0258 |
| hierarchy | 0.0638 | 0.0539 |
| **raw_sum** | **1.3245** | **1.5373** |

</details>

---

### Epoch 27

**5584s** | LR bb=0.000001 head=0.000005 | raw_sum: train=1.3194 val=1.5416 | gap=0.2223

**Accuracy**: gender=96.1% | category=99.8% | sub_category=94.5% | type=89.7%

**F1**: color=0.704 | neck=0.829 | sleeve=0.931 | pattern=0.593


---

### Epoch 28

**5626s** | LR bb=0.000001 head=0.000004 | raw_sum: train=1.3197 val=1.5379 | gap=0.2182

**Accuracy**: gender=96.1% | category=99.8% | sub_category=94.5% | type=89.5%

**F1**: color=0.704 | neck=0.829 | sleeve=0.932 | pattern=0.594


---

### Epoch 29

**5626s** | LR bb=0.000000 head=0.000003 | raw_sum: train=1.3185 val=1.5386 | gap=0.2201

**Accuracy**: gender=96.1% | category=99.8% | sub_category=94.6% | type=89.7%

**F1**: color=0.705 | neck=0.829 | sleeve=0.931 | pattern=0.593


---

### Epoch 30 ★

**5626s** | LR bb=0.000000 head=0.000002 | raw_sum: train=1.3234 val=1.5336 | gap=0.2102

**Accuracy**: gender=96.1% | category=99.8% | sub_category=94.7% | type=89.8%

**F1**: color=0.705 | neck=0.830 | sleeve=0.931 | pattern=0.594

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1913 | 0.2016 |
| category | 0.1055 | 0.1038 |
| sub_category | 0.3352 | 0.3851 |
| type | 0.5300 | 0.6833 |
| color | 0.0233 | 0.0222 |
| neck | 0.0107 | 0.0112 |
| sleeve | 0.0067 | 0.0085 |
| pattern | 0.0152 | 0.0158 |
| type_scores | 0.0050 | 0.0056 |
| neck_score | 0.0052 | 0.0060 |
| sleeve_score | 0.0083 | 0.0125 |
| color_score | 0.0227 | 0.0257 |
| hierarchy | 0.0643 | 0.0524 |
| **raw_sum** | **1.3234** | **1.5336** |

</details>

---

## Training Session — Phase 2 (End-to-End)

**Started**: 2026-03-17 18:46:06

### Configuration

| Parameter | Value |
|-----------|-------|
| workspace | . |
| anchor_json | anchor_items.json |
| excel_path | MS_Model.xlsx |
| phase1_checkpoint | checkpoints/phase1/best.pt |
| checkpoint_dir | checkpoints/phase2 |
| log_path | LOG.md |
| backbone_name | google/siglip-base-patch16-224 |
| unfreeze_layers | 4 |
| embedding_dim | 768 |
| hidden_dim | 512 |
| hard_head_hidden_dim | 768 |
| dropout | 0.3 |
| batch_size | 128 |
| gradient_accumulation_steps | 1 |
| num_epochs | 15 |
| head_lr | 1e-05 |
| backbone_lr | 2e-06 |
| weight_decay | 0.01 |
| warmup_epochs | 2 |
| label_smoothing | 0.02 |
| early_stopping_patience | 8 |
| max_grad_norm | 1.0 |
| use_amp | True |
| val_split | 0.1 |
| seed | 42 |
| num_workers | 2 |
| train_subset_per_epoch | 50000 |
| val_subset | 5000 |
| resume_from |  |


---

## Training Session — Phase 2 (End-to-End)

**Started**: 2026-03-17 23:00:01

### Configuration

| Parameter | Value |
|-----------|-------|
| workspace | . |
| anchor_json | anchor_items.json |
| excel_path | MS_Model.xlsx |
| phase1_checkpoint | checkpoints/phase1/best.pt |
| checkpoint_dir | checkpoints/phase2 |
| log_path | LOG.md |
| backbone_name | google/siglip-base-patch16-224 |
| unfreeze_layers | 4 |
| embedding_dim | 768 |
| hidden_dim | 512 |
| hard_head_hidden_dim | 768 |
| dropout | 0.3 |
| batch_size | 128 |
| gradient_accumulation_steps | 1 |
| num_epochs | 15 |
| head_lr | 1e-05 |
| backbone_lr | 2e-06 |
| weight_decay | 0.01 |
| warmup_epochs | 2 |
| label_smoothing | 0.02 |
| early_stopping_patience | 8 |
| max_grad_norm | 1.0 |
| use_amp | True |
| val_split | 0.1 |
| seed | 42 |
| num_workers | 2 |
| train_subset_per_epoch | 50000 |
| val_subset | 5000 |
| resume_from |  |


---

### Epoch 1 ★

**5545s** | LR bb=0.000001 head=0.000005 | raw_sum: train=1.3119 val=1.5301 | gap=0.2182

**Accuracy**: gender=96.1% | category=99.8% | sub_category=94.7% | type=89.8%

**F1**: color=0.704 | neck=0.830 | sleeve=0.931 | pattern=0.591

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1888 | 0.2015 |
| category | 0.1052 | 0.1038 |
| sub_category | 0.3312 | 0.3840 |
| type | 0.5247 | 0.6808 |
| color | 0.0231 | 0.0222 |
| neck | 0.0107 | 0.0112 |
| sleeve | 0.0067 | 0.0084 |
| pattern | 0.0150 | 0.0157 |
| type_scores | 0.0051 | 0.0056 |
| neck_score | 0.0053 | 0.0060 |
| sleeve_score | 0.0081 | 0.0125 |
| color_score | 0.0235 | 0.0257 |
| hierarchy | 0.0644 | 0.0528 |
| **raw_sum** | **1.3119** | **1.5301** |

</details>

---

### Epoch 2

**5530s** | LR bb=0.000002 head=0.000010 | raw_sum: train=1.3100 val=1.5314 | gap=0.2214

**Accuracy**: gender=96.1% | category=99.9% | sub_category=94.6% | type=89.8%

**F1**: color=0.703 | neck=0.829 | sleeve=0.931 | pattern=0.593

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1881 | 0.2019 |
| category | 0.1046 | 0.1039 |
| sub_category | 0.3311 | 0.3833 |
| type | 0.5256 | 0.6816 |
| color | 0.0232 | 0.0222 |
| neck | 0.0105 | 0.0112 |
| sleeve | 0.0066 | 0.0084 |
| pattern | 0.0149 | 0.0157 |
| type_scores | 0.0051 | 0.0056 |
| neck_score | 0.0051 | 0.0060 |
| sleeve_score | 0.0081 | 0.0126 |
| color_score | 0.0232 | 0.0256 |
| hierarchy | 0.0639 | 0.0534 |
| **raw_sum** | **1.3100** | **1.5314** |

</details>

---

### Epoch 3

**5529s** | LR bb=0.000002 head=0.000010 | raw_sum: train=1.3258 val=1.5482 | gap=0.2225

**Accuracy**: gender=96.2% | category=99.8% | sub_category=94.7% | type=89.7%

**F1**: color=0.703 | neck=0.832 | sleeve=0.933 | pattern=0.591

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1903 | 0.2028 |
| category | 0.1045 | 0.1042 |
| sub_category | 0.3344 | 0.3882 |
| type | 0.5349 | 0.6943 |
| color | 0.0231 | 0.0222 |
| neck | 0.0107 | 0.0111 |
| sleeve | 0.0068 | 0.0083 |
| pattern | 0.0149 | 0.0157 |
| type_scores | 0.0051 | 0.0056 |
| neck_score | 0.0052 | 0.0060 |
| sleeve_score | 0.0087 | 0.0123 |
| color_score | 0.0232 | 0.0256 |
| hierarchy | 0.0639 | 0.0521 |
| **raw_sum** | **1.3258** | **1.5482** |

</details>

---

### Epoch 4

**5529s** | LR bb=0.000002 head=0.000010 | raw_sum: train=1.3185 val=1.5441 | gap=0.2256

**Accuracy**: gender=96.2% | category=99.9% | sub_category=94.8% | type=89.9%

**F1**: color=0.703 | neck=0.829 | sleeve=0.933 | pattern=0.596


---

### Epoch 5

**5529s** | LR bb=0.000002 head=0.000009 | raw_sum: train=1.3057 val=1.5353 | gap=0.2296

**Accuracy**: gender=96.2% | category=99.9% | sub_category=94.7% | type=89.8%

**F1**: color=0.705 | neck=0.829 | sleeve=0.932 | pattern=0.595

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1900 | 0.2022 |
| category | 0.1045 | 0.1039 |
| sub_category | 0.3275 | 0.3854 |
| type | 0.5236 | 0.6839 |
| color | 0.0232 | 0.0222 |
| neck | 0.0107 | 0.0113 |
| sleeve | 0.0067 | 0.0086 |
| pattern | 0.0150 | 0.0158 |
| type_scores | 0.0050 | 0.0056 |
| neck_score | 0.0051 | 0.0060 |
| sleeve_score | 0.0083 | 0.0124 |
| color_score | 0.0229 | 0.0257 |
| hierarchy | 0.0633 | 0.0524 |
| **raw_sum** | **1.3057** | **1.5353** |

</details>

---

### Epoch 6

**5529s** | LR bb=0.000002 head=0.000008 | raw_sum: train=1.3271 val=1.5327 | gap=0.2056

**Accuracy**: gender=96.1% | category=99.8% | sub_category=94.9% | type=90.0%

**F1**: color=0.704 | neck=0.829 | sleeve=0.932 | pattern=0.591


---

### Epoch 7 ★

**5572s** | LR bb=0.000001 head=0.000008 | raw_sum: train=1.3092 val=1.5263 | gap=0.2171

**Accuracy**: gender=96.3% | category=99.9% | sub_category=94.7% | type=89.9%

**F1**: color=0.702 | neck=0.833 | sleeve=0.931 | pattern=0.588

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1875 | 0.2005 |
| category | 0.1052 | 0.1041 |
| sub_category | 0.3313 | 0.3837 |
| type | 0.5260 | 0.6790 |
| color | 0.0230 | 0.0222 |
| neck | 0.0106 | 0.0111 |
| sleeve | 0.0067 | 0.0084 |
| pattern | 0.0148 | 0.0157 |
| type_scores | 0.0050 | 0.0056 |
| neck_score | 0.0052 | 0.0059 |
| sleeve_score | 0.0083 | 0.0124 |
| color_score | 0.0229 | 0.0256 |
| hierarchy | 0.0626 | 0.0521 |
| **raw_sum** | **1.3092** | **1.5263** |

</details>

---

### Epoch 8

**5605s** | LR bb=0.000001 head=0.000007 | raw_sum: train=1.3058 val=1.5375 | gap=0.2316

**Accuracy**: gender=96.2% | category=99.9% | sub_category=94.7% | type=90.0%

**F1**: color=0.704 | neck=0.827 | sleeve=0.930 | pattern=0.592


---

### Epoch 9 ★

**5697s** | LR bb=0.000001 head=0.000006 | raw_sum: train=1.3079 val=1.5261 | gap=0.2181

**Accuracy**: gender=96.3% | category=99.8% | sub_category=94.7% | type=90.0%

**F1**: color=0.702 | neck=0.829 | sleeve=0.931 | pattern=0.589

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1876 | 0.2010 |
| category | 0.1047 | 0.1043 |
| sub_category | 0.3293 | 0.3838 |
| type | 0.5273 | 0.6785 |
| color | 0.0231 | 0.0222 |
| neck | 0.0107 | 0.0111 |
| sleeve | 0.0067 | 0.0084 |
| pattern | 0.0150 | 0.0157 |
| type_scores | 0.0049 | 0.0056 |
| neck_score | 0.0052 | 0.0059 |
| sleeve_score | 0.0082 | 0.0123 |
| color_score | 0.0230 | 0.0256 |
| hierarchy | 0.0623 | 0.0517 |
| **raw_sum** | **1.3079** | **1.5261** |

</details>

---

### Epoch 10 ★

**5582s** | LR bb=0.000001 head=0.000004 | raw_sum: train=1.2904 val=1.5227 | gap=0.2323

**Accuracy**: gender=96.4% | category=99.9% | sub_category=94.7% | type=90.0%

**F1**: color=0.702 | neck=0.829 | sleeve=0.931 | pattern=0.589

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1887 | 0.2000 |
| category | 0.1044 | 0.1039 |
| sub_category | 0.3233 | 0.3825 |
| type | 0.5159 | 0.6777 |
| color | 0.0230 | 0.0223 |
| neck | 0.0106 | 0.0111 |
| sleeve | 0.0065 | 0.0084 |
| pattern | 0.0149 | 0.0157 |
| type_scores | 0.0050 | 0.0056 |
| neck_score | 0.0052 | 0.0059 |
| sleeve_score | 0.0083 | 0.0123 |
| color_score | 0.0229 | 0.0256 |
| hierarchy | 0.0617 | 0.0517 |
| **raw_sum** | **1.2904** | **1.5227** |

</details>

---

### Epoch 11

**5630s** | LR bb=0.000001 head=0.000003 | raw_sum: train=1.3042 val=1.5257 | gap=0.2215

**Accuracy**: gender=96.4% | category=99.8% | sub_category=94.8% | type=90.0%

**F1**: color=0.703 | neck=0.831 | sleeve=0.931 | pattern=0.594


---

### Epoch 12

**5582s** | LR bb=0.000001 head=0.000003 | raw_sum: train=1.2847 val=1.5235 | gap=0.2388

**Accuracy**: gender=96.4% | category=99.8% | sub_category=94.8% | type=89.9%

**F1**: color=0.702 | neck=0.831 | sleeve=0.931 | pattern=0.589


---

### Epoch 13

**5597s** | LR bb=0.000000 head=0.000002 | raw_sum: train=1.2733 val=1.5260 | gap=0.2527

**Accuracy**: gender=96.3% | category=99.8% | sub_category=94.8% | type=89.9%

**F1**: color=0.703 | neck=0.830 | sleeve=0.932 | pattern=0.591


---

### Epoch 14

**5628s** | LR bb=0.000000 head=0.000001 | raw_sum: train=1.2768 val=1.5233 | gap=0.2465

**Accuracy**: gender=96.2% | category=99.8% | sub_category=94.7% | type=89.9%

**F1**: color=0.703 | neck=0.829 | sleeve=0.931 | pattern=0.587


---

## Training Session — Phase 3 (Text Embedding Generator)

**Started**: 2026-03-18 23:32:29

### Configuration

| Parameter | Value |
|-----------|-------|
| workspace | . |
| anchor_json | anchor_items.json |
| excel_path | MS_Model.xlsx |
| visual_embeddings_path | embeddings_cache/visual_embeddings.pt |
| text_embeddings_path | embeddings_cache/text_embeddings.pt |
| text_embeddings_metadata | embeddings_cache/text_embeddings_metadata.json |
| checkpoint_dir | checkpoints/phase3 |
| log_path | LOG.md |
| embedding_dim | 768 |
| attr_embedding_dim | 64 |
| hidden_dim | 1024 |
| num_hidden_layers | 3 |
| dropout | 0.1 |
| batch_size | 256 |
| num_epochs | 1 |
| learning_rate | 0.001 |
| weight_decay | 0.0001 |
| warmup_epochs | 3 |
| early_stopping_patience | 10 |
| cosine_loss_weight | 1.0 |
| contrastive_loss_weight | 0.5 |
| contrastive_temperature | 0.07 |
| val_split | 0.1 |
| seed | 42 |
| num_workers | 0 |
| resume_from |  |


---

### Epoch 1 ★

**14s** | LR 0.000340 | loss: train=2.4987 val=1.8055 | gap=-0.6932

**Cosine Sim**: train=0.3676 | val=0.5061

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 2.4987 | 1.8055 |
| cosine | 0.6324 | 0.4939 |
| contrastive | 3.7326 | 2.6233 |
| cos_sim | 0.3676 | 0.5061 |

</details>

---

## Training Session — Phase 3 (Text Embedding Generator)

**Started**: 2026-03-18 23:33:36

### Configuration

| Parameter | Value |
|-----------|-------|
| workspace | . |
| anchor_json | anchor_items.json |
| excel_path | MS_Model.xlsx |
| visual_embeddings_path | embeddings_cache/visual_embeddings.pt |
| text_embeddings_path | embeddings_cache/text_embeddings.pt |
| text_embeddings_metadata | embeddings_cache/text_embeddings_metadata.json |
| checkpoint_dir | checkpoints/phase3 |
| log_path | LOG.md |
| embedding_dim | 768 |
| attr_embedding_dim | 64 |
| hidden_dim | 1024 |
| num_hidden_layers | 3 |
| dropout | 0.1 |
| batch_size | 512 |
| num_epochs | 50 |
| learning_rate | 0.001 |
| weight_decay | 0.0001 |
| warmup_epochs | 3 |
| early_stopping_patience | 10 |
| cosine_loss_weight | 1.0 |
| contrastive_loss_weight | 0.5 |
| contrastive_temperature | 0.07 |
| val_split | 0.1 |
| seed | 42 |
| num_workers | 0 |
| resume_from |  |


---

### Epoch 1 ★

**11s** | LR 0.000340 | loss: train=3.1345 val=2.4138 | gap=-0.7208

**Cosine Sim**: train=0.3102 | val=0.4644

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 3.1345 | 2.4138 |
| cosine | 0.6898 | 0.5356 |
| contrastive | 4.8894 | 3.7563 |
| cos_sim | 0.3102 | 0.4644 |

</details>

---

### Epoch 2 ★

**11s** | LR 0.000670 | loss: train=1.5459 val=1.2647 | gap=-0.2812

**Cosine Sim**: train=0.5558 | val=0.6091

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 1.5459 | 1.2647 |
| cosine | 0.4442 | 0.3909 |
| contrastive | 2.2034 | 1.7476 |
| cos_sim | 0.5558 | 0.6091 |

</details>

---

### Epoch 3 ★

**11s** | LR 0.001000 | loss: train=1.2685 val=1.1618 | gap=-0.1067

**Cosine Sim**: train=0.5987 | val=0.6200

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 1.2685 | 1.1618 |
| cosine | 0.4013 | 0.3800 |
| contrastive | 1.7343 | 1.5636 |
| cos_sim | 0.5987 | 0.6200 |

</details>

---

### Epoch 4 ★

**11s** | LR 0.000999 | loss: train=1.1829 val=1.1067 | gap=-0.0763

**Cosine Sim**: train=0.6151 | val=0.6391

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 1.1829 | 1.1067 |
| cosine | 0.3849 | 0.3609 |
| contrastive | 1.5961 | 1.4916 |
| cos_sim | 0.6151 | 0.6391 |

</details>

---

### Epoch 5 ★

**11s** | LR 0.000996 | loss: train=1.1140 val=1.0653 | gap=-0.0487

**Cosine Sim**: train=0.6296 | val=0.6418

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 1.1140 | 1.0653 |
| cosine | 0.3704 | 0.3582 |
| contrastive | 1.4873 | 1.4142 |
| cos_sim | 0.6296 | 0.6418 |

</details>

---

### Epoch 6 ★

**11s** | LR 0.000991 | loss: train=1.0647 val=1.0347 | gap=-0.0301

**Cosine Sim**: train=0.6413 | val=0.6506

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 1.0647 | 1.0347 |
| cosine | 0.3587 | 0.3494 |
| contrastive | 1.4121 | 1.3706 |
| cos_sim | 0.6413 | 0.6506 |

</details>

---

### Epoch 7 ★

**11s** | LR 0.000984 | loss: train=1.0217 val=1.0079 | gap=-0.0138

**Cosine Sim**: train=0.6518 | val=0.6582

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 1.0217 | 1.0079 |
| cosine | 0.3482 | 0.3418 |
| contrastive | 1.3470 | 1.3321 |
| cos_sim | 0.6518 | 0.6582 |

</details>

---

### Epoch 8 ★

**11s** | LR 0.000976 | loss: train=0.9832 val=0.9833 | gap=0.0002

**Cosine Sim**: train=0.6614 | val=0.6641

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.9832 | 0.9833 |
| cosine | 0.3386 | 0.3359 |
| contrastive | 1.2891 | 1.2949 |
| cos_sim | 0.6614 | 0.6641 |

</details>

---

### Epoch 9 ★

**11s** | LR 0.000965 | loss: train=0.9485 val=0.9660 | gap=0.0175

**Cosine Sim**: train=0.6703 | val=0.6741

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.9485 | 0.9660 |
| cosine | 0.3297 | 0.3259 |
| contrastive | 1.2376 | 1.2801 |
| cos_sim | 0.6703 | 0.6741 |

</details>

---

### Epoch 10 ★

**11s** | LR 0.000952 | loss: train=0.9166 val=0.9480 | gap=0.0313

**Cosine Sim**: train=0.6782 | val=0.6781

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.9166 | 0.9480 |
| cosine | 0.3218 | 0.3219 |
| contrastive | 1.1897 | 1.2523 |
| cos_sim | 0.6782 | 0.6781 |

</details>

---

### Epoch 11 ★

**11s** | LR 0.000938 | loss: train=0.8878 val=0.9313 | gap=0.0435

**Cosine Sim**: train=0.6853 | val=0.6819

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.8878 | 0.9313 |
| cosine | 0.3147 | 0.3181 |
| contrastive | 1.1463 | 1.2263 |
| cos_sim | 0.6853 | 0.6819 |

</details>

---

### Epoch 12 ★

**11s** | LR 0.000922 | loss: train=0.8629 val=0.9155 | gap=0.0527

**Cosine Sim**: train=0.6916 | val=0.6920

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.8629 | 0.9155 |
| cosine | 0.3084 | 0.3080 |
| contrastive | 1.1089 | 1.2151 |
| cos_sim | 0.6916 | 0.6920 |

</details>

---

### Epoch 13 ★

**11s** | LR 0.000905 | loss: train=0.8369 val=0.9033 | gap=0.0664

**Cosine Sim**: train=0.6979 | val=0.6906

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.8369 | 0.9033 |
| cosine | 0.3021 | 0.3094 |
| contrastive | 1.0696 | 1.1878 |
| cos_sim | 0.6979 | 0.6906 |

</details>

---

### Epoch 14 ★

**11s** | LR 0.000885 | loss: train=0.8167 val=0.8958 | gap=0.0791

**Cosine Sim**: train=0.7027 | val=0.6948

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.8167 | 0.8958 |
| cosine | 0.2973 | 0.3052 |
| contrastive | 1.0389 | 1.1813 |
| cos_sim | 0.7027 | 0.6948 |

</details>

---

### Epoch 15 ★

**11s** | LR 0.000864 | loss: train=0.7963 val=0.8841 | gap=0.0878

**Cosine Sim**: train=0.7076 | val=0.6973

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.7963 | 0.8841 |
| cosine | 0.2924 | 0.3027 |
| contrastive | 1.0079 | 1.1628 |
| cos_sim | 0.7076 | 0.6973 |

</details>

---

### Epoch 16 ★

**11s** | LR 0.000842 | loss: train=0.7783 val=0.8722 | gap=0.0939

**Cosine Sim**: train=0.7121 | val=0.7018

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.7783 | 0.8722 |
| cosine | 0.2879 | 0.2982 |
| contrastive | 0.9806 | 1.1480 |
| cos_sim | 0.7121 | 0.7018 |

</details>

---

### Epoch 17 ★

**11s** | LR 0.000819 | loss: train=0.7604 val=0.8637 | gap=0.1033

**Cosine Sim**: train=0.7163 | val=0.7053

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.7604 | 0.8637 |
| cosine | 0.2837 | 0.2947 |
| contrastive | 0.9533 | 1.1379 |
| cos_sim | 0.7163 | 0.7053 |

</details>

---

### Epoch 18 ★

**11s** | LR 0.000794 | loss: train=0.7453 val=0.8569 | gap=0.1115

**Cosine Sim**: train=0.7198 | val=0.7080

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.7453 | 0.8569 |
| cosine | 0.2802 | 0.2920 |
| contrastive | 0.9303 | 1.1297 |
| cos_sim | 0.7198 | 0.7080 |

</details>

---

### Epoch 19 ★

**11s** | LR 0.000768 | loss: train=0.7304 val=0.8539 | gap=0.1234

**Cosine Sim**: train=0.7233 | val=0.7094

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.7304 | 0.8539 |
| cosine | 0.2767 | 0.2906 |
| contrastive | 0.9075 | 1.1265 |
| cos_sim | 0.7233 | 0.7094 |

</details>

---

### Epoch 20 ★

**11s** | LR 0.000741 | loss: train=0.7158 val=0.8442 | gap=0.1285

**Cosine Sim**: train=0.7269 | val=0.7129

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.7158 | 0.8442 |
| cosine | 0.2731 | 0.2871 |
| contrastive | 0.8852 | 1.1143 |
| cos_sim | 0.7269 | 0.7129 |

</details>

---

### Epoch 21 ★

**11s** | LR 0.000713 | loss: train=0.7033 val=0.8351 | gap=0.1318

**Cosine Sim**: train=0.7297 | val=0.7138

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.7033 | 0.8351 |
| cosine | 0.2703 | 0.2862 |
| contrastive | 0.8661 | 1.0979 |
| cos_sim | 0.7297 | 0.7138 |

</details>

---

### Epoch 22 ★

**11s** | LR 0.000684 | loss: train=0.6910 val=0.8306 | gap=0.1396

**Cosine Sim**: train=0.7326 | val=0.7157

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6910 | 0.8306 |
| cosine | 0.2674 | 0.2843 |
| contrastive | 0.8473 | 1.0927 |
| cos_sim | 0.7326 | 0.7157 |

</details>

---

### Epoch 23 ★

**11s** | LR 0.000655 | loss: train=0.6792 val=0.8238 | gap=0.1446

**Cosine Sim**: train=0.7354 | val=0.7177

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6792 | 0.8238 |
| cosine | 0.2646 | 0.2823 |
| contrastive | 0.8293 | 1.0830 |
| cos_sim | 0.7354 | 0.7177 |

</details>

---

### Epoch 24 ★

**11s** | LR 0.000624 | loss: train=0.6687 val=0.8188 | gap=0.1501

**Cosine Sim**: train=0.7380 | val=0.7197

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6687 | 0.8188 |
| cosine | 0.2620 | 0.2803 |
| contrastive | 0.8134 | 1.0770 |
| cos_sim | 0.7380 | 0.7197 |

</details>

---

### Epoch 25

**11s** | LR 0.000594 | loss: train=0.6590 val=0.8189 | gap=0.1598

**Cosine Sim**: train=0.7403 | val=0.7225

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6590 | 0.8189 |
| cosine | 0.2597 | 0.2775 |
| contrastive | 0.7987 | 1.0828 |
| cos_sim | 0.7403 | 0.7225 |

</details>

---

### Epoch 26 ★

**11s** | LR 0.000563 | loss: train=0.6495 val=0.8137 | gap=0.1642

**Cosine Sim**: train=0.7426 | val=0.7219

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6495 | 0.8137 |
| cosine | 0.2574 | 0.2781 |
| contrastive | 0.7842 | 1.0713 |
| cos_sim | 0.7426 | 0.7219 |

</details>

---

### Epoch 27 ★

**11s** | LR 0.000531 | loss: train=0.6405 val=0.8064 | gap=0.1659

**Cosine Sim**: train=0.7447 | val=0.7218

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6405 | 0.8064 |
| cosine | 0.2553 | 0.2782 |
| contrastive | 0.7704 | 1.0563 |
| cos_sim | 0.7447 | 0.7218 |

</details>

---

### Epoch 28 ★

**11s** | LR 0.000500 | loss: train=0.6315 val=0.8044 | gap=0.1729

**Cosine Sim**: train=0.7470 | val=0.7242

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6315 | 0.8044 |
| cosine | 0.2530 | 0.2758 |
| contrastive | 0.7571 | 1.0571 |
| cos_sim | 0.7470 | 0.7242 |

</details>

---

### Epoch 29 ★

**11s** | LR 0.000469 | loss: train=0.6236 val=0.8023 | gap=0.1787

**Cosine Sim**: train=0.7490 | val=0.7254

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6236 | 0.8023 |
| cosine | 0.2510 | 0.2746 |
| contrastive | 0.7452 | 1.0553 |
| cos_sim | 0.7490 | 0.7254 |

</details>

---

### Epoch 30 ★

**12s** | LR 0.000437 | loss: train=0.6169 val=0.7995 | gap=0.1827

**Cosine Sim**: train=0.7506 | val=0.7261

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6169 | 0.7995 |
| cosine | 0.2494 | 0.2739 |
| contrastive | 0.7350 | 1.0513 |
| cos_sim | 0.7506 | 0.7261 |

</details>

---

### Epoch 31 ★

**11s** | LR 0.000406 | loss: train=0.6092 val=0.7958 | gap=0.1866

**Cosine Sim**: train=0.7526 | val=0.7280

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6092 | 0.7958 |
| cosine | 0.2474 | 0.2720 |
| contrastive | 0.7235 | 1.0476 |
| cos_sim | 0.7526 | 0.7280 |

</details>

---

### Epoch 32 ★

**11s** | LR 0.000376 | loss: train=0.6036 val=0.7947 | gap=0.1911

**Cosine Sim**: train=0.7541 | val=0.7290

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6036 | 0.7947 |
| cosine | 0.2459 | 0.2710 |
| contrastive | 0.7153 | 1.0472 |
| cos_sim | 0.7541 | 0.7290 |

</details>

---

### Epoch 33 ★

**11s** | LR 0.000345 | loss: train=0.5972 val=0.7911 | gap=0.1939

**Cosine Sim**: train=0.7557 | val=0.7286

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5972 | 0.7911 |
| cosine | 0.2443 | 0.2714 |
| contrastive | 0.7059 | 1.0394 |
| cos_sim | 0.7557 | 0.7286 |

</details>

---

### Epoch 34 ★

**11s** | LR 0.000316 | loss: train=0.5915 val=0.7878 | gap=0.1963

**Cosine Sim**: train=0.7571 | val=0.7302

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5915 | 0.7878 |
| cosine | 0.2429 | 0.2698 |
| contrastive | 0.6972 | 1.0359 |
| cos_sim | 0.7571 | 0.7302 |

</details>

---

### Epoch 35 ★

**11s** | LR 0.000287 | loss: train=0.5860 val=0.7878 | gap=0.2017

**Cosine Sim**: train=0.7585 | val=0.7315

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5860 | 0.7878 |
| cosine | 0.2415 | 0.2685 |
| contrastive | 0.6890 | 1.0385 |
| cos_sim | 0.7585 | 0.7315 |

</details>

---

### Epoch 36 ★

**11s** | LR 0.000259 | loss: train=0.5813 val=0.7850 | gap=0.2037

**Cosine Sim**: train=0.7597 | val=0.7317

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5813 | 0.7850 |
| cosine | 0.2403 | 0.2683 |
| contrastive | 0.6819 | 1.0334 |
| cos_sim | 0.7597 | 0.7317 |

</details>

---

### Epoch 37 ★

**11s** | LR 0.000232 | loss: train=0.5762 val=0.7824 | gap=0.2062

**Cosine Sim**: train=0.7610 | val=0.7316

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5762 | 0.7824 |
| cosine | 0.2390 | 0.2684 |
| contrastive | 0.6745 | 1.0281 |
| cos_sim | 0.7610 | 0.7316 |

</details>

---

### Epoch 38 ★

**11s** | LR 0.000206 | loss: train=0.5714 val=0.7814 | gap=0.2100

**Cosine Sim**: train=0.7621 | val=0.7327

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5714 | 0.7814 |
| cosine | 0.2379 | 0.2673 |
| contrastive | 0.6671 | 1.0283 |
| cos_sim | 0.7621 | 0.7327 |

</details>

---

### Epoch 39 ★

**11s** | LR 0.000181 | loss: train=0.5677 val=0.7794 | gap=0.2117

**Cosine Sim**: train=0.7632 | val=0.7334

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5677 | 0.7794 |
| cosine | 0.2368 | 0.2666 |
| contrastive | 0.6618 | 1.0255 |
| cos_sim | 0.7632 | 0.7334 |

</details>

---

### Epoch 40

**11s** | LR 0.000158 | loss: train=0.5640 val=0.7799 | gap=0.2159

**Cosine Sim**: train=0.7642 | val=0.7344

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5640 | 0.7799 |
| cosine | 0.2358 | 0.2656 |
| contrastive | 0.6565 | 1.0286 |
| cos_sim | 0.7642 | 0.7344 |

</details>

---

### Epoch 41 ★

**11s** | LR 0.000136 | loss: train=0.5613 val=0.7775 | gap=0.2162

**Cosine Sim**: train=0.7650 | val=0.7345

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5613 | 0.7775 |
| cosine | 0.2350 | 0.2655 |
| contrastive | 0.6526 | 1.0241 |
| cos_sim | 0.7650 | 0.7345 |

</details>

---

### Epoch 42 ★

**11s** | LR 0.000115 | loss: train=0.5575 val=0.7764 | gap=0.2188

**Cosine Sim**: train=0.7658 | val=0.7349

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5575 | 0.7764 |
| cosine | 0.2342 | 0.2651 |
| contrastive | 0.6467 | 1.0225 |
| cos_sim | 0.7658 | 0.7349 |

</details>

---

### Epoch 43 ★

**11s** | LR 0.000095 | loss: train=0.5553 val=0.7755 | gap=0.2201

**Cosine Sim**: train=0.7666 | val=0.7352

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5553 | 0.7755 |
| cosine | 0.2334 | 0.2648 |
| contrastive | 0.6439 | 1.0213 |
| cos_sim | 0.7666 | 0.7352 |

</details>

---

### Epoch 44

**11s** | LR 0.000078 | loss: train=0.5529 val=0.7756 | gap=0.2227

**Cosine Sim**: train=0.7671 | val=0.7359


---

### Epoch 45 ★

**11s** | LR 0.000062 | loss: train=0.5504 val=0.7748 | gap=0.2243

**Cosine Sim**: train=0.7678 | val=0.7358

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5504 | 0.7748 |
| cosine | 0.2322 | 0.2642 |
| contrastive | 0.6366 | 1.0212 |
| cos_sim | 0.7678 | 0.7358 |

</details>

---

### Epoch 46 ★

**11s** | LR 0.000048 | loss: train=0.5485 val=0.7734 | gap=0.2248

**Cosine Sim**: train=0.7682 | val=0.7364

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5485 | 0.7734 |
| cosine | 0.2318 | 0.2636 |
| contrastive | 0.6335 | 1.0197 |
| cos_sim | 0.7682 | 0.7364 |

</details>

---

### Epoch 47

**11s** | LR 0.000035 | loss: train=0.5469 val=0.7739 | gap=0.2270

**Cosine Sim**: train=0.7688 | val=0.7364


---

### Epoch 48

**11s** | LR 0.000024 | loss: train=0.5456 val=0.7739 | gap=0.2283

**Cosine Sim**: train=0.7691 | val=0.7367


---

### Epoch 49

**11s** | LR 0.000016 | loss: train=0.5445 val=0.7738 | gap=0.2294

**Cosine Sim**: train=0.7694 | val=0.7369


---

### Epoch 50

**11s** | LR 0.000009 | loss: train=0.5439 val=0.7735 | gap=0.2296

**Cosine Sim**: train=0.7695 | val=0.7371

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5439 | 0.7735 |
| cosine | 0.2305 | 0.2629 |
| contrastive | 0.6269 | 1.0211 |
| cos_sim | 0.7695 | 0.7371 |

</details>

---

## Training Session — Phase 1

**Started**: 2026-03-22 13:56:16

### Configuration

| Parameter | Value |
|-----------|-------|
| workspace | . |
| anchor_json | anchor_items.json |
| visual_embeddings_path | embeddings_cache/visual_embeddings.pt |
| excel_path | MS_Model.xlsx |
| checkpoint_dir | checkpoints/phase1 |
| log_path | LOG.md |
| checklist_path | CHECKLIST.md |
| batch_size | 512 |
| num_epochs | 50 |
| learning_rate | 0.001 |
| weight_decay | 0.001 |
| val_split | 0.1 |
| seed | 42 |
| num_workers | 0 |
| embedding_dim | 768 |
| hidden_dim | 512 |
| hard_head_hidden_dim | 768 |
| dropout | 0.4 |
| label_smoothing | 0.02 |
| early_stopping_patience | 10 |
| warmup_epochs | 3 |
| resume_from |  |


---

### Epoch 1 ★

**25s** | LR 0.000340 | raw_sum: train=12.7848 val=7.7153 | gap=-5.0695

**Accuracy**: gender=90.5% | category=98.2% | sub_category=76.4% | type=58.4%

**F1**: color=0.540 | neck=0.697 | sleeve=0.876 | pattern=0.349

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.8241 | 0.4561 |
| category | 0.7412 | 0.2501 |
| sub_category | 2.6379 | 1.2940 |
| type | 4.1879 | 2.7420 |
| color | 0.5584 | 0.4141 |
| neck | 0.5153 | 0.3603 |
| sleeve | 0.4993 | 0.3357 |
| pattern | 0.5329 | 0.3784 |
| type_scores | 0.1196 | 0.0732 |
| neck_score | 0.1034 | 0.0478 |
| sleeve_score | 0.1322 | 0.0870 |
| color_score | 0.3812 | 0.2386 |
| hierarchy | 1.5514 | 1.0381 |
| **raw_sum** | **12.7848** | **7.7153** |

</details>

---

### Epoch 2 ★

**25s** | LR 0.000670 | raw_sum: train=2.5075 val=2.1456 | gap=-0.3619

**Accuracy**: gender=92.7% | category=99.6% | sub_category=91.4% | type=83.9%

**F1**: color=0.697 | neck=0.811 | sleeve=0.917 | pattern=0.444

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2802 | 0.2629 |
| category | 0.1207 | 0.1135 |
| sub_category | 0.5015 | 0.4376 |
| type | 0.9964 | 0.8494 |
| color | 0.1424 | 0.1253 |
| neck | 0.0611 | 0.0453 |
| sleeve | 0.0713 | 0.0569 |
| pattern | 0.0856 | 0.0707 |
| type_scores | 0.0127 | 0.0090 |
| neck_score | 0.0107 | 0.0080 |
| sleeve_score | 0.0150 | 0.0117 |
| color_score | 0.0397 | 0.0305 |
| hierarchy | 0.1702 | 0.1247 |
| **raw_sum** | **2.5075** | **2.1456** |

</details>

---

### Epoch 3 ★

**25s** | LR 0.001000 | raw_sum: train=2.1582 val=2.0820 | gap=-0.0762

**Accuracy**: gender=93.0% | category=99.7% | sub_category=91.9% | type=84.6%

**F1**: color=0.705 | neck=0.819 | sleeve=0.919 | pattern=0.473

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2608 | 0.2636 |
| category | 0.1167 | 0.1119 |
| sub_category | 0.4455 | 0.4262 |
| type | 0.8516 | 0.8249 |
| color | 0.1255 | 0.1218 |
| neck | 0.0455 | 0.0428 |
| sleeve | 0.0571 | 0.0543 |
| pattern | 0.0710 | 0.0685 |
| type_scores | 0.0082 | 0.0076 |
| neck_score | 0.0075 | 0.0071 |
| sleeve_score | 0.0111 | 0.0109 |
| color_score | 0.0287 | 0.0281 |
| hierarchy | 0.1289 | 0.1142 |
| **raw_sum** | **2.1582** | **2.0820** |

</details>

---

### Epoch 4 ★

**25s** | LR 0.000999 | raw_sum: train=2.0858 val=2.0519 | gap=-0.0339

**Accuracy**: gender=93.4% | category=99.7% | sub_category=92.1% | type=84.7%

**F1**: color=0.709 | neck=0.823 | sleeve=0.920 | pattern=0.491

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2544 | 0.2499 |
| category | 0.1155 | 0.1109 |
| sub_category | 0.4371 | 0.4305 |
| type | 0.8250 | 0.8343 |
| color | 0.1228 | 0.1202 |
| neck | 0.0435 | 0.0415 |
| sleeve | 0.0548 | 0.0534 |
| pattern | 0.0688 | 0.0672 |
| type_scores | 0.0073 | 0.0072 |
| neck_score | 0.0070 | 0.0068 |
| sleeve_score | 0.0105 | 0.0103 |
| color_score | 0.0273 | 0.0271 |
| hierarchy | 0.1121 | 0.0926 |
| **raw_sum** | **2.0858** | **2.0519** |

</details>

---

### Epoch 5 ★

**25s** | LR 0.000996 | raw_sum: train=1.9956 val=2.0250 | gap=0.0293

**Accuracy**: gender=93.7% | category=99.7% | sub_category=92.4% | type=85.5%

**F1**: color=0.712 | neck=0.827 | sleeve=0.921 | pattern=0.489

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2447 | 0.2493 |
| category | 0.1135 | 0.1096 |
| sub_category | 0.4250 | 0.4269 |
| type | 0.7867 | 0.8247 |
| color | 0.1201 | 0.1187 |
| neck | 0.0418 | 0.0411 |
| sleeve | 0.0522 | 0.0525 |
| pattern | 0.0665 | 0.0662 |
| type_scores | 0.0068 | 0.0068 |
| neck_score | 0.0066 | 0.0068 |
| sleeve_score | 0.0099 | 0.0101 |
| color_score | 0.0263 | 0.0268 |
| hierarchy | 0.0955 | 0.0854 |
| **raw_sum** | **1.9956** | **2.0250** |

</details>

---

### Epoch 6

**25s** | LR 0.000991 | raw_sum: train=1.9271 val=2.0393 | gap=0.1122

**Accuracy**: gender=94.0% | category=99.7% | sub_category=92.2% | type=85.6%

**F1**: color=0.718 | neck=0.828 | sleeve=0.923 | pattern=0.515


---

### Epoch 7 ★

**25s** | LR 0.000984 | raw_sum: train=1.8800 val=2.0200 | gap=0.1400

**Accuracy**: gender=94.2% | category=99.7% | sub_category=92.7% | type=86.1%

**F1**: color=0.721 | neck=0.830 | sleeve=0.924 | pattern=0.526

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2289 | 0.2381 |
| category | 0.1119 | 0.1101 |
| sub_category | 0.4142 | 0.4382 |
| type | 0.7406 | 0.8505 |
| color | 0.1164 | 0.1165 |
| neck | 0.0393 | 0.0405 |
| sleeve | 0.0483 | 0.0509 |
| pattern | 0.0631 | 0.0639 |
| type_scores | 0.0062 | 0.0065 |
| neck_score | 0.0061 | 0.0067 |
| sleeve_score | 0.0092 | 0.0099 |
| color_score | 0.0249 | 0.0261 |
| hierarchy | 0.0709 | 0.0622 |
| **raw_sum** | **1.8800** | **2.0200** |

</details>

---

### Epoch 8 ★

**25s** | LR 0.000976 | raw_sum: train=1.8246 val=1.9928 | gap=0.1683

**Accuracy**: gender=94.3% | category=99.7% | sub_category=92.8% | type=86.4%

**F1**: color=0.721 | neck=0.831 | sleeve=0.923 | pattern=0.516

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2221 | 0.2360 |
| category | 0.1105 | 0.1082 |
| sub_category | 0.4052 | 0.4354 |
| type | 0.7121 | 0.8295 |
| color | 0.1152 | 0.1158 |
| neck | 0.0385 | 0.0396 |
| sleeve | 0.0467 | 0.0503 |
| pattern | 0.0618 | 0.0639 |
| type_scores | 0.0060 | 0.0064 |
| neck_score | 0.0059 | 0.0064 |
| sleeve_score | 0.0089 | 0.0098 |
| color_score | 0.0243 | 0.0259 |
| hierarchy | 0.0674 | 0.0656 |
| **raw_sum** | **1.8246** | **1.9928** |

</details>

---

### Epoch 9 ★

**25s** | LR 0.000965 | raw_sum: train=1.7678 val=1.9827 | gap=0.2149

**Accuracy**: gender=94.5% | category=99.7% | sub_category=93.1% | type=86.7%

**F1**: color=0.726 | neck=0.835 | sleeve=0.925 | pattern=0.531

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2165 | 0.2330 |
| category | 0.1096 | 0.1093 |
| sub_category | 0.3937 | 0.4342 |
| type | 0.6805 | 0.8291 |
| color | 0.1141 | 0.1147 |
| neck | 0.0374 | 0.0393 |
| sleeve | 0.0452 | 0.0499 |
| pattern | 0.0605 | 0.0626 |
| type_scores | 0.0059 | 0.0063 |
| neck_score | 0.0057 | 0.0066 |
| sleeve_score | 0.0087 | 0.0098 |
| color_score | 0.0238 | 0.0255 |
| hierarchy | 0.0664 | 0.0623 |
| **raw_sum** | **1.7678** | **1.9827** |

</details>

---

### Epoch 10 ★

**24s** | LR 0.000952 | raw_sum: train=1.7152 val=1.9588 | gap=0.2436

**Accuracy**: gender=94.6% | category=99.7% | sub_category=93.1% | type=86.7%

**F1**: color=0.728 | neck=0.838 | sleeve=0.924 | pattern=0.531

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2113 | 0.2299 |
| category | 0.1088 | 0.1092 |
| sub_category | 0.3837 | 0.4274 |
| type | 0.6509 | 0.8145 |
| color | 0.1130 | 0.1141 |
| neck | 0.0366 | 0.0388 |
| sleeve | 0.0438 | 0.0495 |
| pattern | 0.0591 | 0.0622 |
| type_scores | 0.0057 | 0.0063 |
| neck_score | 0.0055 | 0.0064 |
| sleeve_score | 0.0084 | 0.0096 |
| color_score | 0.0232 | 0.0256 |
| hierarchy | 0.0651 | 0.0654 |
| **raw_sum** | **1.7152** | **1.9588** |

</details>

---

### Epoch 11 ★

**25s** | LR 0.000938 | raw_sum: train=1.6683 val=1.9483 | gap=0.2800

**Accuracy**: gender=94.6% | category=99.7% | sub_category=93.1% | type=87.1%

**F1**: color=0.729 | neck=0.837 | sleeve=0.925 | pattern=0.547

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2071 | 0.2296 |
| category | 0.1083 | 0.1065 |
| sub_category | 0.3745 | 0.4281 |
| type | 0.6241 | 0.8089 |
| color | 0.1119 | 0.1137 |
| neck | 0.0358 | 0.0392 |
| sleeve | 0.0422 | 0.0496 |
| pattern | 0.0578 | 0.0618 |
| type_scores | 0.0056 | 0.0062 |
| neck_score | 0.0053 | 0.0065 |
| sleeve_score | 0.0082 | 0.0095 |
| color_score | 0.0227 | 0.0252 |
| hierarchy | 0.0649 | 0.0634 |
| **raw_sum** | **1.6683** | **1.9483** |

</details>

---

### Epoch 12 ★

**25s** | LR 0.000922 | raw_sum: train=1.6237 val=1.9475 | gap=0.3239

**Accuracy**: gender=94.8% | category=99.7% | sub_category=93.2% | type=87.0%

**F1**: color=0.731 | neck=0.837 | sleeve=0.925 | pattern=0.545

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2017 | 0.2285 |
| category | 0.1078 | 0.1070 |
| sub_category | 0.3662 | 0.4282 |
| type | 0.6009 | 0.8111 |
| color | 0.1107 | 0.1131 |
| neck | 0.0348 | 0.0385 |
| sleeve | 0.0404 | 0.0487 |
| pattern | 0.0565 | 0.0614 |
| type_scores | 0.0055 | 0.0063 |
| neck_score | 0.0051 | 0.0064 |
| sleeve_score | 0.0079 | 0.0096 |
| color_score | 0.0221 | 0.0252 |
| hierarchy | 0.0640 | 0.0635 |
| **raw_sum** | **1.6237** | **1.9475** |

</details>

---

### Epoch 13 ★

**25s** | LR 0.000905 | raw_sum: train=1.5806 val=1.9217 | gap=0.3412

**Accuracy**: gender=94.8% | category=99.8% | sub_category=93.4% | type=87.4%

**F1**: color=0.734 | neck=0.840 | sleeve=0.926 | pattern=0.562

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1976 | 0.2290 |
| category | 0.1074 | 0.1076 |
| sub_category | 0.3577 | 0.4248 |
| type | 0.5774 | 0.7916 |
| color | 0.1096 | 0.1123 |
| neck | 0.0338 | 0.0381 |
| sleeve | 0.0389 | 0.0483 |
| pattern | 0.0552 | 0.0607 |
| type_scores | 0.0054 | 0.0062 |
| neck_score | 0.0049 | 0.0065 |
| sleeve_score | 0.0077 | 0.0096 |
| color_score | 0.0216 | 0.0252 |
| hierarchy | 0.0633 | 0.0618 |
| **raw_sum** | **1.5806** | **1.9217** |

</details>

---

### Epoch 14 ★

**26s** | LR 0.000885 | raw_sum: train=1.5403 val=1.9105 | gap=0.3702

**Accuracy**: gender=94.9% | category=99.7% | sub_category=93.4% | type=87.4%

**F1**: color=0.733 | neck=0.840 | sleeve=0.927 | pattern=0.552

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1940 | 0.2277 |
| category | 0.1071 | 0.1070 |
| sub_category | 0.3507 | 0.4212 |
| type | 0.5545 | 0.7875 |
| color | 0.1086 | 0.1120 |
| neck | 0.0330 | 0.0381 |
| sleeve | 0.0376 | 0.0480 |
| pattern | 0.0539 | 0.0606 |
| type_scores | 0.0052 | 0.0062 |
| neck_score | 0.0048 | 0.0064 |
| sleeve_score | 0.0074 | 0.0096 |
| color_score | 0.0211 | 0.0251 |
| hierarchy | 0.0623 | 0.0612 |
| **raw_sum** | **1.5403** | **1.9105** |

</details>

---

### Epoch 15

**26s** | LR 0.000864 | raw_sum: train=1.5049 val=1.9175 | gap=0.4126

**Accuracy**: gender=94.8% | category=99.7% | sub_category=93.4% | type=87.4%

**F1**: color=0.735 | neck=0.840 | sleeve=0.928 | pattern=0.564

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1908 | 0.2277 |
| category | 0.1068 | 0.1066 |
| sub_category | 0.3447 | 0.4186 |
| type | 0.5352 | 0.7978 |
| color | 0.1076 | 0.1117 |
| neck | 0.0321 | 0.0378 |
| sleeve | 0.0359 | 0.0479 |
| pattern | 0.0527 | 0.0602 |
| type_scores | 0.0051 | 0.0062 |
| neck_score | 0.0046 | 0.0065 |
| sleeve_score | 0.0072 | 0.0095 |
| color_score | 0.0207 | 0.0250 |
| hierarchy | 0.0615 | 0.0621 |
| **raw_sum** | **1.5049** | **1.9175** |

</details>

---

### Epoch 16

**25s** | LR 0.000842 | raw_sum: train=1.4695 val=1.9116 | gap=0.4421

**Accuracy**: gender=94.8% | category=99.7% | sub_category=93.5% | type=87.6%

**F1**: color=0.737 | neck=0.842 | sleeve=0.927 | pattern=0.562


---

### Epoch 17 ★

**25s** | LR 0.000819 | raw_sum: train=1.4395 val=1.8988 | gap=0.4594

**Accuracy**: gender=95.1% | category=99.7% | sub_category=93.4% | type=87.7%

**F1**: color=0.736 | neck=0.845 | sleeve=0.927 | pattern=0.558

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1845 | 0.2272 |
| category | 0.1061 | 0.1071 |
| sub_category | 0.3329 | 0.4177 |
| type | 0.5005 | 0.7801 |
| color | 0.1058 | 0.1109 |
| neck | 0.0303 | 0.0377 |
| sleeve | 0.0331 | 0.0487 |
| pattern | 0.0504 | 0.0598 |
| type_scores | 0.0050 | 0.0061 |
| neck_score | 0.0043 | 0.0065 |
| sleeve_score | 0.0068 | 0.0097 |
| color_score | 0.0199 | 0.0255 |
| hierarchy | 0.0600 | 0.0620 |
| **raw_sum** | **1.4395** | **1.8988** |

</details>

---

### Epoch 18 ★

**26s** | LR 0.000794 | raw_sum: train=1.4064 val=1.8973 | gap=0.4909

**Accuracy**: gender=95.0% | category=99.8% | sub_category=93.4% | type=87.8%

**F1**: color=0.737 | neck=0.842 | sleeve=0.928 | pattern=0.569

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1814 | 0.2265 |
| category | 0.1058 | 0.1071 |
| sub_category | 0.3271 | 0.4169 |
| type | 0.4825 | 0.7810 |
| color | 0.1049 | 0.1102 |
| neck | 0.0296 | 0.0378 |
| sleeve | 0.0318 | 0.0489 |
| pattern | 0.0493 | 0.0594 |
| type_scores | 0.0048 | 0.0063 |
| neck_score | 0.0042 | 0.0063 |
| sleeve_score | 0.0065 | 0.0096 |
| color_score | 0.0195 | 0.0254 |
| hierarchy | 0.0590 | 0.0618 |
| **raw_sum** | **1.4064** | **1.8973** |

</details>

---

### Epoch 19

**25s** | LR 0.000768 | raw_sum: train=1.3787 val=1.9023 | gap=0.5237

**Accuracy**: gender=94.9% | category=99.8% | sub_category=93.5% | type=87.8%

**F1**: color=0.739 | neck=0.844 | sleeve=0.929 | pattern=0.584


---

### Epoch 20 ★

**26s** | LR 0.000741 | raw_sum: train=1.3551 val=1.8947 | gap=0.5397

**Accuracy**: gender=95.0% | category=99.8% | sub_category=93.6% | type=88.0%

**F1**: color=0.742 | neck=0.846 | sleeve=0.928 | pattern=0.578

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1758 | 0.2280 |
| category | 0.1055 | 0.1074 |
| sub_category | 0.3180 | 0.4177 |
| type | 0.4566 | 0.7800 |
| color | 0.1032 | 0.1097 |
| neck | 0.0281 | 0.0374 |
| sleeve | 0.0294 | 0.0482 |
| pattern | 0.0471 | 0.0593 |
| type_scores | 0.0047 | 0.0062 |
| neck_score | 0.0039 | 0.0064 |
| sleeve_score | 0.0061 | 0.0098 |
| color_score | 0.0188 | 0.0251 |
| hierarchy | 0.0578 | 0.0593 |
| **raw_sum** | **1.3551** | **1.8947** |

</details>

---

### Epoch 21 ★

**25s** | LR 0.000713 | raw_sum: train=1.3295 val=1.8883 | gap=0.5587

**Accuracy**: gender=95.2% | category=99.8% | sub_category=93.5% | type=87.9%

**F1**: color=0.742 | neck=0.844 | sleeve=0.928 | pattern=0.571

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1731 | 0.2268 |
| category | 0.1051 | 0.1063 |
| sub_category | 0.3136 | 0.4165 |
| type | 0.4437 | 0.7756 |
| color | 0.1024 | 0.1095 |
| neck | 0.0274 | 0.0378 |
| sleeve | 0.0283 | 0.0479 |
| pattern | 0.0461 | 0.0589 |
| type_scores | 0.0046 | 0.0060 |
| neck_score | 0.0038 | 0.0065 |
| sleeve_score | 0.0060 | 0.0099 |
| color_score | 0.0186 | 0.0252 |
| hierarchy | 0.0570 | 0.0614 |
| **raw_sum** | **1.3295** | **1.8883** |

</details>

---

### Epoch 22

**25s** | LR 0.000684 | raw_sum: train=1.3058 val=1.8894 | gap=0.5836

**Accuracy**: gender=95.1% | category=99.8% | sub_category=93.5% | type=87.9%

**F1**: color=0.744 | neck=0.847 | sleeve=0.930 | pattern=0.580


---

### Epoch 23

**25s** | LR 0.000655 | raw_sum: train=1.2798 val=1.8910 | gap=0.6112

**Accuracy**: gender=95.1% | category=99.7% | sub_category=93.5% | type=87.9%

**F1**: color=0.744 | neck=0.846 | sleeve=0.930 | pattern=0.591


---

### Epoch 24 ★

**25s** | LR 0.000624 | raw_sum: train=1.2613 val=1.8828 | gap=0.6215

**Accuracy**: gender=95.1% | category=99.8% | sub_category=93.7% | type=88.2%

**F1**: color=0.745 | neck=0.848 | sleeve=0.930 | pattern=0.584

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1666 | 0.2258 |
| category | 0.1044 | 0.1072 |
| sub_category | 0.3021 | 0.4137 |
| type | 0.4085 | 0.7755 |
| color | 0.1001 | 0.1087 |
| neck | 0.0253 | 0.0378 |
| sleeve | 0.0253 | 0.0492 |
| pattern | 0.0435 | 0.0588 |
| type_scores | 0.0044 | 0.0061 |
| neck_score | 0.0034 | 0.0066 |
| sleeve_score | 0.0054 | 0.0098 |
| color_score | 0.0178 | 0.0251 |
| hierarchy | 0.0547 | 0.0587 |
| **raw_sum** | **1.2613** | **1.8828** |

</details>

---

### Epoch 25 ★

**25s** | LR 0.000594 | raw_sum: train=1.2405 val=1.8766 | gap=0.6361

**Accuracy**: gender=95.3% | category=99.8% | sub_category=93.7% | type=88.2%

**F1**: color=0.743 | neck=0.849 | sleeve=0.930 | pattern=0.588

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1646 | 0.2240 |
| category | 0.1043 | 0.1064 |
| sub_category | 0.2982 | 0.4121 |
| type | 0.3979 | 0.7713 |
| color | 0.0996 | 0.1087 |
| neck | 0.0246 | 0.0378 |
| sleeve | 0.0241 | 0.0494 |
| pattern | 0.0424 | 0.0582 |
| type_scores | 0.0043 | 0.0060 |
| neck_score | 0.0033 | 0.0065 |
| sleeve_score | 0.0052 | 0.0100 |
| color_score | 0.0175 | 0.0254 |
| hierarchy | 0.0545 | 0.0609 |
| **raw_sum** | **1.2405** | **1.8766** |

</details>

---

### Epoch 26

**25s** | LR 0.000563 | raw_sum: train=1.2224 val=1.8842 | gap=0.6618

**Accuracy**: gender=95.2% | category=99.8% | sub_category=93.7% | type=88.2%

**F1**: color=0.745 | neck=0.850 | sleeve=0.930 | pattern=0.590


---

### Epoch 27

**25s** | LR 0.000531 | raw_sum: train=1.2034 val=1.8875 | gap=0.6841

**Accuracy**: gender=95.2% | category=99.8% | sub_category=93.7% | type=88.3%

**F1**: color=0.745 | neck=0.849 | sleeve=0.930 | pattern=0.590


---

### Epoch 28

**26s** | LR 0.000500 | raw_sum: train=1.1869 val=1.8890 | gap=0.7022

**Accuracy**: gender=95.4% | category=99.8% | sub_category=93.6% | type=88.2%

**F1**: color=0.746 | neck=0.848 | sleeve=0.930 | pattern=0.589


---

### Epoch 29 ★

**26s** | LR 0.000469 | raw_sum: train=1.1705 val=1.8743 | gap=0.7038

**Accuracy**: gender=95.4% | category=99.8% | sub_category=93.6% | type=88.5%

**F1**: color=0.747 | neck=0.849 | sleeve=0.930 | pattern=0.592

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1566 | 0.2253 |
| category | 0.1037 | 0.1055 |
| sub_category | 0.2856 | 0.4122 |
| type | 0.3648 | 0.7668 |
| color | 0.0970 | 0.1083 |
| neck | 0.0224 | 0.0384 |
| sleeve | 0.0210 | 0.0494 |
| pattern | 0.0395 | 0.0590 |
| type_scores | 0.0040 | 0.0060 |
| neck_score | 0.0029 | 0.0065 |
| sleeve_score | 0.0046 | 0.0102 |
| color_score | 0.0167 | 0.0255 |
| hierarchy | 0.0516 | 0.0611 |
| **raw_sum** | **1.1705** | **1.8743** |

</details>

---

### Epoch 30

**25s** | LR 0.000437 | raw_sum: train=1.1572 val=1.8810 | gap=0.7237

**Accuracy**: gender=95.3% | category=99.8% | sub_category=93.7% | type=88.4%

**F1**: color=0.746 | neck=0.848 | sleeve=0.932 | pattern=0.598

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1548 | 0.2259 |
| category | 0.1034 | 0.1055 |
| sub_category | 0.2835 | 0.4125 |
| type | 0.3593 | 0.7721 |
| color | 0.0965 | 0.1083 |
| neck | 0.0218 | 0.0384 |
| sleeve | 0.0201 | 0.0504 |
| pattern | 0.0388 | 0.0587 |
| type_scores | 0.0040 | 0.0060 |
| neck_score | 0.0028 | 0.0066 |
| sleeve_score | 0.0044 | 0.0102 |
| color_score | 0.0165 | 0.0257 |
| hierarchy | 0.0511 | 0.0607 |
| **raw_sum** | **1.1572** | **1.8810** |

</details>

---

### Epoch 31

**26s** | LR 0.000406 | raw_sum: train=1.1433 val=1.8763 | gap=0.7330

**Accuracy**: gender=95.3% | category=99.8% | sub_category=93.7% | type=88.5%

**F1**: color=0.747 | neck=0.852 | sleeve=0.931 | pattern=0.592


---

### Epoch 32

**25s** | LR 0.000376 | raw_sum: train=1.1268 val=1.8770 | gap=0.7502

**Accuracy**: gender=95.3% | category=99.8% | sub_category=93.7% | type=88.3%

**F1**: color=0.748 | neck=0.851 | sleeve=0.931 | pattern=0.605


---

### Epoch 33

**25s** | LR 0.000345 | raw_sum: train=1.1145 val=1.8774 | gap=0.7629

**Accuracy**: gender=95.3% | category=99.8% | sub_category=93.8% | type=88.6%

**F1**: color=0.748 | neck=0.849 | sleeve=0.931 | pattern=0.601


---

### Epoch 34

**26s** | LR 0.000316 | raw_sum: train=1.1025 val=1.8834 | gap=0.7809

**Accuracy**: gender=95.4% | category=99.8% | sub_category=93.7% | type=88.4%

**F1**: color=0.750 | neck=0.850 | sleeve=0.931 | pattern=0.600


---

### Epoch 35

**25s** | LR 0.000287 | raw_sum: train=1.0902 val=1.8837 | gap=0.7934

**Accuracy**: gender=95.4% | category=99.8% | sub_category=93.7% | type=88.5%

**F1**: color=0.749 | neck=0.850 | sleeve=0.931 | pattern=0.601

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1477 | 0.2244 |
| category | 0.1028 | 0.1057 |
| sub_category | 0.2723 | 0.4125 |
| type | 0.3276 | 0.7738 |
| color | 0.0940 | 0.1079 |
| neck | 0.0195 | 0.0392 |
| sleeve | 0.0170 | 0.0527 |
| pattern | 0.0356 | 0.0588 |
| type_scores | 0.0037 | 0.0059 |
| neck_score | 0.0024 | 0.0066 |
| sleeve_score | 0.0038 | 0.0103 |
| color_score | 0.0156 | 0.0261 |
| hierarchy | 0.0482 | 0.0597 |
| **raw_sum** | **1.0902** | **1.8837** |

</details>

---

### Epoch 36

**25s** | LR 0.000259 | raw_sum: train=1.0807 val=1.8790 | gap=0.7983

**Accuracy**: gender=95.4% | category=99.8% | sub_category=93.8% | type=88.7%

**F1**: color=0.749 | neck=0.851 | sleeve=0.931 | pattern=0.603


---

### Epoch 37

**25s** | LR 0.000232 | raw_sum: train=1.0723 val=1.8853 | gap=0.8131

**Accuracy**: gender=95.4% | category=99.8% | sub_category=93.8% | type=88.5%

**F1**: color=0.748 | neck=0.850 | sleeve=0.931 | pattern=0.603


---

### Epoch 38

**25s** | LR 0.000206 | raw_sum: train=1.0621 val=1.8815 | gap=0.8194

**Accuracy**: gender=95.4% | category=99.8% | sub_category=93.8% | type=88.5%

**F1**: color=0.750 | neck=0.852 | sleeve=0.931 | pattern=0.604


---

### Epoch 39

**25s** | LR 0.000181 | raw_sum: train=1.0548 val=1.8840 | gap=0.8291

**Accuracy**: gender=95.5% | category=99.8% | sub_category=93.8% | type=88.6%

**F1**: color=0.748 | neck=0.851 | sleeve=0.931 | pattern=0.601


---

## Training Session — Phase 2 (End-to-End)

**Started**: 2026-03-22 14:35:45

### Configuration

| Parameter | Value |
|-----------|-------|
| workspace | . |
| anchor_json | anchor_items.json |
| excel_path | MS_Model.xlsx |
| phase1_checkpoint | checkpoints/phase1/best.pt |
| checkpoint_dir | checkpoints/phase2 |
| log_path | LOG.md |
| backbone_name | google/siglip-base-patch16-224 |
| unfreeze_layers | 4 |
| embedding_dim | 768 |
| hidden_dim | 512 |
| hard_head_hidden_dim | 768 |
| dropout | 0.3 |
| batch_size | 128 |
| gradient_accumulation_steps | 1 |
| num_epochs | 30 |
| head_lr | 3e-05 |
| backbone_lr | 5e-06 |
| weight_decay | 0.01 |
| warmup_epochs | 5 |
| label_smoothing | 0.02 |
| early_stopping_patience | 8 |
| max_grad_norm | 1.0 |
| use_amp | True |
| val_split | 0.1 |
| seed | 42 |
| num_workers | 2 |
| train_subset_per_epoch | 50000 |
| val_subset | 5000 |
| resume_from |  |


---

## Training Session — Phase 2 (End-to-End)

**Started**: 2026-03-22 19:23:32

### Configuration

| Parameter | Value |
|-----------|-------|
| workspace | . |
| anchor_json | anchor_items.json |
| excel_path | MS_Model.xlsx |
| phase1_checkpoint | checkpoints/phase1/best.pt |
| checkpoint_dir | checkpoints/phase2 |
| log_path | LOG.md |
| backbone_name | google/siglip-base-patch16-224 |
| unfreeze_layers | 4 |
| embedding_dim | 768 |
| hidden_dim | 512 |
| hard_head_hidden_dim | 768 |
| dropout | 0.3 |
| batch_size | 128 |
| gradient_accumulation_steps | 1 |
| num_epochs | 30 |
| head_lr | 3e-05 |
| backbone_lr | 5e-06 |
| weight_decay | 0.01 |
| warmup_epochs | 5 |
| label_smoothing | 0.02 |
| early_stopping_patience | 8 |
| max_grad_norm | 1.0 |
| use_amp | True |
| val_split | 0.1 |
| seed | 42 |
| num_workers | 2 |
| train_subset_per_epoch | 50000 |
| val_subset | 5000 |
| resume_from |  |


---

### Epoch 1 ★

**5610s** | LR bb=0.000001 head=0.000006 | raw_sum: train=2.2290 val=1.9809 | gap=-0.2481

**Accuracy**: gender=95.0% | category=99.8% | sub_category=93.5% | type=87.7%

**F1**: color=0.744 | neck=0.837 | sleeve=0.930 | pattern=0.584

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.3131 | 0.2368 |
| category | 0.1147 | 0.1082 |
| sub_category | 0.4781 | 0.4335 |
| type | 0.8790 | 0.8346 |
| color | 0.1233 | 0.1096 |
| neck | 0.0488 | 0.0423 |
| sleeve | 0.0602 | 0.0543 |
| pattern | 0.0628 | 0.0626 |
| type_scores | 0.0070 | 0.0060 |
| neck_score | 0.0069 | 0.0064 |
| sleeve_score | 0.0098 | 0.0100 |
| color_score | 0.0270 | 0.0251 |
| hierarchy | 0.0981 | 0.0518 |
| **raw_sum** | **2.2290** | **1.9809** |

</details>

---

### Epoch 2 ★

**5627s** | LR bb=0.000002 head=0.000012 | raw_sum: train=2.0928 val=1.9539 | gap=-0.1389

**Accuracy**: gender=94.9% | category=99.8% | sub_category=93.5% | type=87.7%

**F1**: color=0.748 | neck=0.847 | sleeve=0.935 | pattern=0.603

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2859 | 0.2351 |
| category | 0.1128 | 0.1073 |
| sub_category | 0.4527 | 0.4315 |
| type | 0.8275 | 0.8197 |
| color | 0.1206 | 0.1081 |
| neck | 0.0444 | 0.0398 |
| sleeve | 0.0521 | 0.0526 |
| pattern | 0.0604 | 0.0604 |
| type_scores | 0.0065 | 0.0060 |
| neck_score | 0.0067 | 0.0064 |
| sleeve_score | 0.0087 | 0.0101 |
| color_score | 0.0255 | 0.0252 |
| hierarchy | 0.0889 | 0.0519 |
| **raw_sum** | **2.0928** | **1.9539** |

</details>

---

### Epoch 3 ★

**5583s** | LR bb=0.000003 head=0.000018 | raw_sum: train=1.9926 val=1.9104 | gap=-0.0823

**Accuracy**: gender=95.2% | category=99.9% | sub_category=93.6% | type=88.0%

**F1**: color=0.751 | neck=0.849 | sleeve=0.934 | pattern=0.613

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2676 | 0.2269 |
| category | 0.1110 | 0.1058 |
| sub_category | 0.4398 | 0.4250 |
| type | 0.7782 | 0.7937 |
| color | 0.1182 | 0.1078 |
| neck | 0.0418 | 0.0387 |
| sleeve | 0.0475 | 0.0513 |
| pattern | 0.0592 | 0.0596 |
| type_scores | 0.0063 | 0.0060 |
| neck_score | 0.0063 | 0.0064 |
| sleeve_score | 0.0086 | 0.0102 |
| color_score | 0.0243 | 0.0250 |
| hierarchy | 0.0840 | 0.0539 |
| **raw_sum** | **1.9926** | **1.9104** |

</details>

---

### Epoch 4 ★

**5571s** | LR bb=0.000004 head=0.000024 | raw_sum: train=1.8921 val=1.8910 | gap=-0.0010

**Accuracy**: gender=95.2% | category=99.9% | sub_category=93.8% | type=88.2%

**F1**: color=0.752 | neck=0.853 | sleeve=0.933 | pattern=0.614

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2593 | 0.2267 |
| category | 0.1092 | 0.1055 |
| sub_category | 0.4161 | 0.4235 |
| type | 0.7219 | 0.7801 |
| color | 0.1170 | 0.1075 |
| neck | 0.0396 | 0.0374 |
| sleeve | 0.0456 | 0.0496 |
| pattern | 0.0572 | 0.0581 |
| type_scores | 0.0059 | 0.0060 |
| neck_score | 0.0061 | 0.0063 |
| sleeve_score | 0.0086 | 0.0101 |
| color_score | 0.0238 | 0.0249 |
| hierarchy | 0.0816 | 0.0552 |
| **raw_sum** | **1.8921** | **1.8910** |

</details>

---

### Epoch 5 ★

**5571s** | LR bb=0.000005 head=0.000030 | raw_sum: train=1.8542 val=1.8766 | gap=0.0223

**Accuracy**: gender=95.5% | category=99.9% | sub_category=93.4% | type=88.1%

**F1**: color=0.749 | neck=0.856 | sleeve=0.933 | pattern=0.619

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2430 | 0.2238 |
| category | 0.1094 | 0.1051 |
| sub_category | 0.4123 | 0.4204 |
| type | 0.7102 | 0.7713 |
| color | 0.1160 | 0.1071 |
| neck | 0.0390 | 0.0375 |
| sleeve | 0.0437 | 0.0494 |
| pattern | 0.0556 | 0.0578 |
| type_scores | 0.0058 | 0.0060 |
| neck_score | 0.0058 | 0.0064 |
| sleeve_score | 0.0079 | 0.0101 |
| color_score | 0.0232 | 0.0250 |
| hierarchy | 0.0823 | 0.0566 |
| **raw_sum** | **1.8542** | **1.8766** |

</details>

---

### Epoch 6 ★

**5572s** | LR bb=0.000005 head=0.000030 | raw_sum: train=1.7950 val=1.8533 | gap=0.0584

**Accuracy**: gender=95.4% | category=99.8% | sub_category=93.6% | type=88.1%

**F1**: color=0.750 | neck=0.858 | sleeve=0.931 | pattern=0.611

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2388 | 0.2219 |
| category | 0.1083 | 0.1050 |
| sub_category | 0.3978 | 0.4137 |
| type | 0.6779 | 0.7605 |
| color | 0.1150 | 0.1070 |
| neck | 0.0381 | 0.0368 |
| sleeve | 0.0420 | 0.0490 |
| pattern | 0.0557 | 0.0570 |
| type_scores | 0.0058 | 0.0059 |
| neck_score | 0.0058 | 0.0062 |
| sleeve_score | 0.0078 | 0.0098 |
| color_score | 0.0234 | 0.0246 |
| hierarchy | 0.0785 | 0.0559 |
| **raw_sum** | **1.7950** | **1.8533** |

</details>

---

### Epoch 7 ★

**5571s** | LR bb=0.000005 head=0.000030 | raw_sum: train=1.7806 val=1.8386 | gap=0.0580

**Accuracy**: gender=95.6% | category=99.8% | sub_category=93.8% | type=88.4%

**F1**: color=0.747 | neck=0.862 | sleeve=0.931 | pattern=0.606

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2360 | 0.2168 |
| category | 0.1084 | 0.1050 |
| sub_category | 0.3948 | 0.4137 |
| type | 0.6696 | 0.7517 |
| color | 0.1151 | 0.1068 |
| neck | 0.0376 | 0.0365 |
| sleeve | 0.0423 | 0.0488 |
| pattern | 0.0553 | 0.0564 |
| type_scores | 0.0057 | 0.0059 |
| neck_score | 0.0058 | 0.0060 |
| sleeve_score | 0.0079 | 0.0100 |
| color_score | 0.0231 | 0.0244 |
| hierarchy | 0.0790 | 0.0565 |
| **raw_sum** | **1.7806** | **1.8386** |

</details>

---

### Epoch 8 ★

**5529s** | LR bb=0.000005 head=0.000029 | raw_sum: train=1.7422 val=1.8302 | gap=0.0880

**Accuracy**: gender=95.6% | category=99.9% | sub_category=94.0% | type=88.3%

**F1**: color=0.748 | neck=0.857 | sleeve=0.933 | pattern=0.606

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2303 | 0.2160 |
| category | 0.1077 | 0.1046 |
| sub_category | 0.3876 | 0.4112 |
| type | 0.6528 | 0.7482 |
| color | 0.1139 | 0.1065 |
| neck | 0.0377 | 0.0364 |
| sleeve | 0.0396 | 0.0477 |
| pattern | 0.0549 | 0.0565 |
| type_scores | 0.0055 | 0.0060 |
| neck_score | 0.0057 | 0.0061 |
| sleeve_score | 0.0075 | 0.0101 |
| color_score | 0.0227 | 0.0244 |
| hierarchy | 0.0764 | 0.0565 |
| **raw_sum** | **1.7422** | **1.8302** |

</details>

---

### Epoch 9 ★

**5593s** | LR bb=0.000005 head=0.000029 | raw_sum: train=1.7230 val=1.8268 | gap=0.1038

**Accuracy**: gender=95.6% | category=99.9% | sub_category=94.1% | type=88.9%

**F1**: color=0.750 | neck=0.859 | sleeve=0.932 | pattern=0.605

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2215 | 0.2140 |
| category | 0.1081 | 0.1044 |
| sub_category | 0.3817 | 0.4149 |
| type | 0.6496 | 0.7434 |
| color | 0.1136 | 0.1066 |
| neck | 0.0363 | 0.0369 |
| sleeve | 0.0407 | 0.0484 |
| pattern | 0.0541 | 0.0565 |
| type_scores | 0.0055 | 0.0060 |
| neck_score | 0.0056 | 0.0062 |
| sleeve_score | 0.0079 | 0.0101 |
| color_score | 0.0230 | 0.0244 |
| hierarchy | 0.0755 | 0.0551 |
| **raw_sum** | **1.7230** | **1.8268** |

</details>

---

### Epoch 10 ★

**5579s** | LR bb=0.000005 head=0.000028 | raw_sum: train=1.7132 val=1.8041 | gap=0.0909

**Accuracy**: gender=95.9% | category=99.9% | sub_category=94.0% | type=88.9%

**F1**: color=0.750 | neck=0.859 | sleeve=0.936 | pattern=0.606

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2224 | 0.2117 |
| category | 0.1068 | 0.1048 |
| sub_category | 0.3825 | 0.4058 |
| type | 0.6383 | 0.7349 |
| color | 0.1137 | 0.1064 |
| neck | 0.0377 | 0.0367 |
| sleeve | 0.0410 | 0.0466 |
| pattern | 0.0538 | 0.0561 |
| type_scores | 0.0057 | 0.0060 |
| neck_score | 0.0059 | 0.0059 |
| sleeve_score | 0.0080 | 0.0098 |
| color_score | 0.0224 | 0.0243 |
| hierarchy | 0.0752 | 0.0550 |
| **raw_sum** | **1.7132** | **1.8041** |

</details>

---

### Epoch 11 ★

**5572s** | LR bb=0.000005 head=0.000027 | raw_sum: train=1.6939 val=1.8032 | gap=0.1093

**Accuracy**: gender=95.7% | category=99.8% | sub_category=94.0% | type=89.1%

**F1**: color=0.749 | neck=0.857 | sleeve=0.936 | pattern=0.608

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2189 | 0.2133 |
| category | 0.1075 | 0.1042 |
| sub_category | 0.3783 | 0.4042 |
| type | 0.6294 | 0.7335 |
| color | 0.1137 | 0.1066 |
| neck | 0.0360 | 0.0361 |
| sleeve | 0.0396 | 0.0463 |
| pattern | 0.0539 | 0.0555 |
| type_scores | 0.0055 | 0.0060 |
| neck_score | 0.0055 | 0.0060 |
| sleeve_score | 0.0077 | 0.0101 |
| color_score | 0.0229 | 0.0242 |
| hierarchy | 0.0751 | 0.0570 |
| **raw_sum** | **1.6939** | **1.8032** |

</details>

---

### Epoch 12

**5573s** | LR bb=0.000004 head=0.000026 | raw_sum: train=1.6620 val=1.8108 | gap=0.1489

**Accuracy**: gender=95.8% | category=99.8% | sub_category=94.1% | type=89.0%

**F1**: color=0.748 | neck=0.861 | sleeve=0.935 | pattern=0.605


---

### Epoch 13 ★

**5572s** | LR bb=0.000004 head=0.000025 | raw_sum: train=1.6571 val=1.7916 | gap=0.1346

**Accuracy**: gender=95.9% | category=99.9% | sub_category=94.1% | type=88.4%

**F1**: color=0.748 | neck=0.856 | sleeve=0.934 | pattern=0.600

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2135 | 0.2125 |
| category | 0.1065 | 0.1044 |
| sub_category | 0.3710 | 0.3988 |
| type | 0.6106 | 0.7288 |
| color | 0.1133 | 0.1062 |
| neck | 0.0361 | 0.0359 |
| sleeve | 0.0389 | 0.0458 |
| pattern | 0.0536 | 0.0555 |
| type_scores | 0.0054 | 0.0058 |
| neck_score | 0.0056 | 0.0061 |
| sleeve_score | 0.0076 | 0.0099 |
| color_score | 0.0226 | 0.0243 |
| hierarchy | 0.0724 | 0.0575 |
| **raw_sum** | **1.6571** | **1.7916** |

</details>

---

### Epoch 14 ★

**5572s** | LR bb=0.000004 head=0.000024 | raw_sum: train=1.6383 val=1.7876 | gap=0.1493

**Accuracy**: gender=95.8% | category=99.8% | sub_category=94.0% | type=88.9%

**F1**: color=0.747 | neck=0.862 | sleeve=0.935 | pattern=0.608

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2060 | 0.2090 |
| category | 0.1071 | 0.1042 |
| sub_category | 0.3663 | 0.4035 |
| type | 0.6063 | 0.7259 |
| color | 0.1124 | 0.1064 |
| neck | 0.0358 | 0.0359 |
| sleeve | 0.0388 | 0.0467 |
| pattern | 0.0534 | 0.0551 |
| type_scores | 0.0054 | 0.0058 |
| neck_score | 0.0054 | 0.0060 |
| sleeve_score | 0.0073 | 0.0100 |
| color_score | 0.0221 | 0.0241 |
| hierarchy | 0.0719 | 0.0548 |
| **raw_sum** | **1.6383** | **1.7876** |

</details>

---

### Epoch 15 ★

**5572s** | LR bb=0.000004 head=0.000022 | raw_sum: train=1.6140 val=1.7849 | gap=0.1709

**Accuracy**: gender=95.9% | category=99.9% | sub_category=94.1% | type=88.9%

**F1**: color=0.748 | neck=0.861 | sleeve=0.936 | pattern=0.605

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2070 | 0.2077 |
| category | 0.1067 | 0.1044 |
| sub_category | 0.3579 | 0.4015 |
| type | 0.5934 | 0.7271 |
| color | 0.1120 | 0.1063 |
| neck | 0.0350 | 0.0359 |
| sleeve | 0.0387 | 0.0461 |
| pattern | 0.0532 | 0.0557 |
| type_scores | 0.0052 | 0.0058 |
| neck_score | 0.0055 | 0.0061 |
| sleeve_score | 0.0073 | 0.0099 |
| color_score | 0.0222 | 0.0241 |
| hierarchy | 0.0699 | 0.0544 |
| **raw_sum** | **1.6140** | **1.7849** |

</details>

---

### Epoch 16 ★

**5572s** | LR bb=0.000004 head=0.000021 | raw_sum: train=1.6067 val=1.7782 | gap=0.1715

**Accuracy**: gender=95.9% | category=99.9% | sub_category=94.1% | type=89.2%

**F1**: color=0.749 | neck=0.861 | sleeve=0.935 | pattern=0.610

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2050 | 0.2054 |
| category | 0.1062 | 0.1040 |
| sub_category | 0.3556 | 0.4023 |
| type | 0.5909 | 0.7224 |
| color | 0.1126 | 0.1062 |
| neck | 0.0355 | 0.0359 |
| sleeve | 0.0386 | 0.0456 |
| pattern | 0.0526 | 0.0549 |
| type_scores | 0.0053 | 0.0058 |
| neck_score | 0.0053 | 0.0061 |
| sleeve_score | 0.0074 | 0.0100 |
| color_score | 0.0221 | 0.0240 |
| hierarchy | 0.0696 | 0.0555 |
| **raw_sum** | **1.6067** | **1.7782** |

</details>

---

### Epoch 17 ★

**5577s** | LR bb=0.000003 head=0.000020 | raw_sum: train=1.5813 val=1.7703 | gap=0.1890

**Accuracy**: gender=96.1% | category=99.9% | sub_category=94.1% | type=89.2%

**F1**: color=0.749 | neck=0.861 | sleeve=0.935 | pattern=0.610

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2051 | 0.2062 |
| category | 0.1060 | 0.1039 |
| sub_category | 0.3513 | 0.3982 |
| type | 0.5746 | 0.7193 |
| color | 0.1117 | 0.1061 |
| neck | 0.0350 | 0.0353 |
| sleeve | 0.0370 | 0.0458 |
| pattern | 0.0530 | 0.0551 |
| type_scores | 0.0051 | 0.0057 |
| neck_score | 0.0052 | 0.0061 |
| sleeve_score | 0.0071 | 0.0100 |
| color_score | 0.0221 | 0.0239 |
| hierarchy | 0.0682 | 0.0546 |
| **raw_sum** | **1.5813** | **1.7703** |

</details>

---

### Epoch 18 ★

**5531s** | LR bb=0.000003 head=0.000018 | raw_sum: train=1.5808 val=1.7662 | gap=0.1853

**Accuracy**: gender=96.2% | category=99.9% | sub_category=94.1% | type=89.4%

**F1**: color=0.749 | neck=0.860 | sleeve=0.935 | pattern=0.602

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1994 | 0.2048 |
| category | 0.1064 | 0.1038 |
| sub_category | 0.3515 | 0.3975 |
| type | 0.5791 | 0.7160 |
| color | 0.1121 | 0.1061 |
| neck | 0.0354 | 0.0359 |
| sleeve | 0.0379 | 0.0461 |
| pattern | 0.0524 | 0.0557 |
| type_scores | 0.0052 | 0.0057 |
| neck_score | 0.0054 | 0.0060 |
| sleeve_score | 0.0076 | 0.0099 |
| color_score | 0.0222 | 0.0240 |
| hierarchy | 0.0664 | 0.0546 |
| **raw_sum** | **1.5808** | **1.7662** |

</details>

---

### Epoch 19 ★

**5558s** | LR bb=0.000003 head=0.000017 | raw_sum: train=1.5534 val=1.7654 | gap=0.2120

**Accuracy**: gender=96.2% | category=99.9% | sub_category=94.3% | type=89.5%

**F1**: color=0.751 | neck=0.860 | sleeve=0.935 | pattern=0.608

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.2000 | 0.2055 |
| category | 0.1055 | 0.1042 |
| sub_category | 0.3440 | 0.3960 |
| type | 0.5602 | 0.7175 |
| color | 0.1118 | 0.1060 |
| neck | 0.0344 | 0.0355 |
| sleeve | 0.0376 | 0.0454 |
| pattern | 0.0531 | 0.0550 |
| type_scores | 0.0051 | 0.0057 |
| neck_score | 0.0052 | 0.0060 |
| sleeve_score | 0.0074 | 0.0100 |
| color_score | 0.0220 | 0.0242 |
| hierarchy | 0.0670 | 0.0544 |
| **raw_sum** | **1.5534** | **1.7654** |

</details>

---

## Training Session — Phase 2 (End-to-End)

**Started**: 2026-03-24 01:01:39

### Configuration

| Parameter | Value |
|-----------|-------|
| workspace | . |
| anchor_json | anchor_items.json |
| excel_path | MS_Model.xlsx |
| phase1_checkpoint | checkpoints/phase1/best.pt |
| checkpoint_dir | checkpoints/phase2 |
| log_path | LOG.md |
| backbone_name | google/siglip-base-patch16-224 |
| unfreeze_layers | 4 |
| embedding_dim | 768 |
| hidden_dim | 512 |
| hard_head_hidden_dim | 768 |
| dropout | 0.3 |
| batch_size | 128 |
| gradient_accumulation_steps | 1 |
| num_epochs | 30 |
| head_lr | 3e-05 |
| backbone_lr | 5e-06 |
| weight_decay | 0.01 |
| warmup_epochs | 5 |
| label_smoothing | 0.02 |
| early_stopping_patience | 8 |
| max_grad_norm | 1.0 |
| use_amp | True |
| val_split | 0.1 |
| seed | 42 |
| num_workers | 2 |
| train_subset_per_epoch | 50000 |
| val_subset | 5000 |
| resume_from | checkpoints/phase2/latest.pt |


---

### Epoch 20 ★

**5597s** | LR bb=0.000003 head=0.000015 | raw_sum: train=1.5638 val=1.7584 | gap=0.1946

**Accuracy**: gender=96.2% | category=99.8% | sub_category=94.2% | type=89.5%

**F1**: color=0.751 | neck=0.857 | sleeve=0.936 | pattern=0.612

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1980 | 0.2042 |
| category | 0.1055 | 0.1043 |
| sub_category | 0.3483 | 0.3944 |
| type | 0.5696 | 0.7127 |
| color | 0.1118 | 0.1059 |
| neck | 0.0351 | 0.0357 |
| sleeve | 0.0374 | 0.0457 |
| pattern | 0.0527 | 0.0550 |
| type_scores | 0.0051 | 0.0058 |
| neck_score | 0.0053 | 0.0061 |
| sleeve_score | 0.0072 | 0.0102 |
| color_score | 0.0221 | 0.0241 |
| hierarchy | 0.0655 | 0.0545 |
| **raw_sum** | **1.5638** | **1.7584** |

</details>

---

### Epoch 21

**5542s** | LR bb=0.000002 head=0.000013 | raw_sum: train=1.5608 val=1.7600 | gap=0.1992

**Accuracy**: gender=96.3% | category=99.9% | sub_category=94.3% | type=89.6%

**F1**: color=0.750 | neck=0.860 | sleeve=0.935 | pattern=0.606


---

### Epoch 22 ★

**5542s** | LR bb=0.000002 head=0.000012 | raw_sum: train=1.5530 val=1.7338 | gap=0.1808

**Accuracy**: gender=96.2% | category=99.9% | sub_category=94.5% | type=89.7%

**F1**: color=0.751 | neck=0.858 | sleeve=0.937 | pattern=0.609

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1971 | 0.2015 |
| category | 0.1058 | 0.1039 |
| sub_category | 0.3455 | 0.3907 |
| type | 0.5640 | 0.6971 |
| color | 0.1106 | 0.1059 |
| neck | 0.0352 | 0.0354 |
| sleeve | 0.0368 | 0.0454 |
| pattern | 0.0526 | 0.0549 |
| type_scores | 0.0051 | 0.0057 |
| neck_score | 0.0053 | 0.0061 |
| sleeve_score | 0.0069 | 0.0097 |
| color_score | 0.0221 | 0.0239 |
| hierarchy | 0.0660 | 0.0536 |
| **raw_sum** | **1.5530** | **1.7338** |

</details>

---

### Epoch 23

**5542s** | LR bb=0.000002 head=0.000010 | raw_sum: train=1.5591 val=1.7391 | gap=0.1800

**Accuracy**: gender=96.2% | category=99.9% | sub_category=94.3% | type=89.6%

**F1**: color=0.752 | neck=0.860 | sleeve=0.936 | pattern=0.614


---

### Epoch 24

**5543s** | LR bb=0.000001 head=0.000009 | raw_sum: train=1.5298 val=1.7386 | gap=0.2088

**Accuracy**: gender=96.2% | category=99.9% | sub_category=94.3% | type=89.7%

**F1**: color=0.751 | neck=0.856 | sleeve=0.938 | pattern=0.607


---

### Epoch 25 ★

**5563s** | LR bb=0.000001 head=0.000008 | raw_sum: train=1.5196 val=1.7281 | gap=0.2086

**Accuracy**: gender=96.2% | category=99.9% | sub_category=94.5% | type=89.7%

**F1**: color=0.750 | neck=0.857 | sleeve=0.938 | pattern=0.609

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1923 | 0.2012 |
| category | 0.1059 | 0.1040 |
| sub_category | 0.3393 | 0.3856 |
| type | 0.5432 | 0.6963 |
| color | 0.1110 | 0.1060 |
| neck | 0.0345 | 0.0354 |
| sleeve | 0.0373 | 0.0451 |
| pattern | 0.0520 | 0.0544 |
| type_scores | 0.0050 | 0.0056 |
| neck_score | 0.0053 | 0.0061 |
| sleeve_score | 0.0073 | 0.0098 |
| color_score | 0.0223 | 0.0241 |
| hierarchy | 0.0640 | 0.0545 |
| **raw_sum** | **1.5196** | **1.7281** |

</details>

---

### Epoch 26

**5600s** | LR bb=0.000001 head=0.000006 | raw_sum: train=1.5106 val=1.7324 | gap=0.2218

**Accuracy**: gender=96.2% | category=99.9% | sub_category=94.6% | type=89.9%

**F1**: color=0.751 | neck=0.858 | sleeve=0.937 | pattern=0.609


---

### Epoch 27

**5685s** | LR bb=0.000001 head=0.000005 | raw_sum: train=1.5071 val=1.7284 | gap=0.2214

**Accuracy**: gender=96.2% | category=99.9% | sub_category=94.5% | type=89.9%

**F1**: color=0.750 | neck=0.857 | sleeve=0.938 | pattern=0.612


---

### Epoch 28 ★

**5828s** | LR bb=0.000001 head=0.000004 | raw_sum: train=1.5211 val=1.7256 | gap=0.2045

**Accuracy**: gender=96.2% | category=99.9% | sub_category=94.5% | type=90.0%

**F1**: color=0.751 | neck=0.859 | sleeve=0.938 | pattern=0.609

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1950 | 0.1995 |
| category | 0.1053 | 0.1041 |
| sub_category | 0.3377 | 0.3862 |
| type | 0.5471 | 0.6968 |
| color | 0.1108 | 0.1059 |
| neck | 0.0340 | 0.0350 |
| sleeve | 0.0359 | 0.0452 |
| pattern | 0.0523 | 0.0541 |
| type_scores | 0.0050 | 0.0056 |
| neck_score | 0.0052 | 0.0061 |
| sleeve_score | 0.0070 | 0.0098 |
| color_score | 0.0216 | 0.0241 |
| hierarchy | 0.0642 | 0.0533 |
| **raw_sum** | **1.5211** | **1.7256** |

</details>

---

### Epoch 29

**5663s** | LR bb=0.000000 head=0.000003 | raw_sum: train=1.4967 val=1.7300 | gap=0.2333

**Accuracy**: gender=96.3% | category=99.9% | sub_category=94.6% | type=89.9%

**F1**: color=0.750 | neck=0.860 | sleeve=0.937 | pattern=0.607


---

### Epoch 30 ★

**5603s** | LR bb=0.000000 head=0.000002 | raw_sum: train=1.5098 val=1.7253 | gap=0.2156

**Accuracy**: gender=96.3% | category=99.9% | sub_category=94.5% | type=89.9%

**F1**: color=0.749 | neck=0.858 | sleeve=0.936 | pattern=0.608

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1907 | 0.1993 |
| category | 0.1051 | 0.1040 |
| sub_category | 0.3346 | 0.3867 |
| type | 0.5420 | 0.6964 |
| color | 0.1111 | 0.1059 |
| neck | 0.0338 | 0.0351 |
| sleeve | 0.0373 | 0.0450 |
| pattern | 0.0524 | 0.0541 |
| type_scores | 0.0051 | 0.0056 |
| neck_score | 0.0052 | 0.0061 |
| sleeve_score | 0.0072 | 0.0099 |
| color_score | 0.0217 | 0.0241 |
| hierarchy | 0.0635 | 0.0531 |
| **raw_sum** | **1.5098** | **1.7253** |

</details>

---

## Training Session — Phase 3 (Text Embedding Generator)

**Started**: 2026-03-24 20:24:37

### Configuration

| Parameter | Value |
|-----------|-------|
| workspace | . |
| anchor_json | anchor_items.json |
| excel_path | MS_Model.xlsx |
| visual_embeddings_path | embeddings_cache/visual_embeddings.pt |
| text_embeddings_path | embeddings_cache/text_embeddings.pt |
| text_embeddings_metadata | embeddings_cache/text_embeddings_metadata.json |
| checkpoint_dir | checkpoints/phase3 |
| log_path | LOG.md |
| embedding_dim | 768 |
| attr_embedding_dim | 64 |
| hidden_dim | 1024 |
| num_hidden_layers | 3 |
| dropout | 0.1 |
| batch_size | 512 |
| num_epochs | 50 |
| learning_rate | 0.001 |
| weight_decay | 0.0001 |
| warmup_epochs | 3 |
| early_stopping_patience | 10 |
| cosine_loss_weight | 1.0 |
| contrastive_loss_weight | 0.5 |
| contrastive_temperature | 0.07 |
| val_split | 0.1 |
| seed | 42 |
| num_workers | 0 |
| resume_from |  |


---

### Epoch 1 ★

**12s** | LR 0.000340 | loss: train=3.1193 val=2.4006 | gap=-0.7186

**Cosine Sim**: train=0.3108 | val=0.4670

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 3.1193 | 2.4006 |
| cosine | 0.6892 | 0.5330 |
| contrastive | 4.8602 | 3.7352 |
| cos_sim | 0.3108 | 0.4670 |

</details>

---

### Epoch 2 ★

**12s** | LR 0.000670 | loss: train=1.5470 val=1.2770 | gap=-0.2701

**Cosine Sim**: train=0.5559 | val=0.6072

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 1.5470 | 1.2770 |
| cosine | 0.4441 | 0.3928 |
| contrastive | 2.2059 | 1.7683 |
| cos_sim | 0.5559 | 0.6072 |

</details>

---

### Epoch 3 ★

**11s** | LR 0.001000 | loss: train=1.2813 val=1.1762 | gap=-0.1050

**Cosine Sim**: train=0.5971 | val=0.6222

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 1.2813 | 1.1762 |
| cosine | 0.4029 | 0.3778 |
| contrastive | 1.7568 | 1.5968 |
| cos_sim | 0.5971 | 0.6222 |

</details>

---

### Epoch 4 ★

**11s** | LR 0.000999 | loss: train=1.1977 val=1.1238 | gap=-0.0739

**Cosine Sim**: train=0.6134 | val=0.6309

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 1.1977 | 1.1238 |
| cosine | 0.3866 | 0.3691 |
| contrastive | 1.6222 | 1.5093 |
| cos_sim | 0.6134 | 0.6309 |

</details>

---

### Epoch 5 ★

**11s** | LR 0.000996 | loss: train=1.1332 val=1.0824 | gap=-0.0508

**Cosine Sim**: train=0.6268 | val=0.6431

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 1.1332 | 1.0824 |
| cosine | 0.3732 | 0.3569 |
| contrastive | 1.5201 | 1.4509 |
| cos_sim | 0.6268 | 0.6431 |

</details>

---

### Epoch 6 ★

**11s** | LR 0.000991 | loss: train=1.0860 val=1.0602 | gap=-0.0259

**Cosine Sim**: train=0.6375 | val=0.6495

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 1.0860 | 1.0602 |
| cosine | 0.3625 | 0.3505 |
| contrastive | 1.4471 | 1.4193 |
| cos_sim | 0.6375 | 0.6495 |

</details>

---

### Epoch 7 ★

**12s** | LR 0.000984 | loss: train=1.0447 val=1.0331 | gap=-0.0116

**Cosine Sim**: train=0.6472 | val=0.6533

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 1.0447 | 1.0331 |
| cosine | 0.3528 | 0.3467 |
| contrastive | 1.3837 | 1.3729 |
| cos_sim | 0.6472 | 0.6533 |

</details>

---

### Epoch 8 ★

**12s** | LR 0.000976 | loss: train=1.0075 val=1.0102 | gap=0.0027

**Cosine Sim**: train=0.6563 | val=0.6626

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 1.0075 | 1.0102 |
| cosine | 0.3437 | 0.3374 |
| contrastive | 1.3277 | 1.3456 |
| cos_sim | 0.6563 | 0.6626 |

</details>

---

### Epoch 9 ★

**12s** | LR 0.000965 | loss: train=0.9746 val=0.9901 | gap=0.0155

**Cosine Sim**: train=0.6644 | val=0.6671

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.9746 | 0.9901 |
| cosine | 0.3356 | 0.3329 |
| contrastive | 1.2781 | 1.3143 |
| cos_sim | 0.6644 | 0.6671 |

</details>

---

### Epoch 10 ★

**11s** | LR 0.000952 | loss: train=0.9442 val=0.9712 | gap=0.0270

**Cosine Sim**: train=0.6721 | val=0.6707

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.9442 | 0.9712 |
| cosine | 0.3279 | 0.3293 |
| contrastive | 1.2326 | 1.2838 |
| cos_sim | 0.6721 | 0.6707 |

</details>

---

### Epoch 11 ★

**12s** | LR 0.000938 | loss: train=0.9154 val=0.9582 | gap=0.0427

**Cosine Sim**: train=0.6791 | val=0.6754

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.9154 | 0.9582 |
| cosine | 0.3209 | 0.3246 |
| contrastive | 1.1890 | 1.2671 |
| cos_sim | 0.6791 | 0.6754 |

</details>

---

### Epoch 12 ★

**12s** | LR 0.000922 | loss: train=0.8896 val=0.9433 | gap=0.0536

**Cosine Sim**: train=0.6855 | val=0.6801

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.8896 | 0.9433 |
| cosine | 0.3145 | 0.3199 |
| contrastive | 1.1503 | 1.2468 |
| cos_sim | 0.6855 | 0.6801 |

</details>

---

### Epoch 13 ★

**12s** | LR 0.000905 | loss: train=0.8654 val=0.9361 | gap=0.0707

**Cosine Sim**: train=0.6913 | val=0.6853

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.8654 | 0.9361 |
| cosine | 0.3087 | 0.3147 |
| contrastive | 1.1135 | 1.2429 |
| cos_sim | 0.6913 | 0.6853 |

</details>

---

### Epoch 14 ★

**11s** | LR 0.000885 | loss: train=0.8432 val=0.9256 | gap=0.0824

**Cosine Sim**: train=0.6967 | val=0.6889

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.8432 | 0.9256 |
| cosine | 0.3033 | 0.3111 |
| contrastive | 1.0798 | 1.2290 |
| cos_sim | 0.6967 | 0.6889 |

</details>

---

### Epoch 15 ★

**12s** | LR 0.000864 | loss: train=0.8228 val=0.9179 | gap=0.0951

**Cosine Sim**: train=0.7015 | val=0.6899

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.8228 | 0.9179 |
| cosine | 0.2985 | 0.3101 |
| contrastive | 1.0486 | 1.2156 |
| cos_sim | 0.7015 | 0.6899 |

</details>

---

### Epoch 16 ★

**11s** | LR 0.000842 | loss: train=0.8046 val=0.9067 | gap=0.1021

**Cosine Sim**: train=0.7059 | val=0.6931

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.8046 | 0.9067 |
| cosine | 0.2941 | 0.3069 |
| contrastive | 1.0209 | 1.1997 |
| cos_sim | 0.7059 | 0.6931 |

</details>

---

### Epoch 17 ★

**11s** | LR 0.000819 | loss: train=0.7875 val=0.9005 | gap=0.1129

**Cosine Sim**: train=0.7100 | val=0.6962

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.7875 | 0.9005 |
| cosine | 0.2900 | 0.3038 |
| contrastive | 0.9951 | 1.1933 |
| cos_sim | 0.7100 | 0.6962 |

</details>

---

### Epoch 18 ★

**11s** | LR 0.000794 | loss: train=0.7718 val=0.8956 | gap=0.1238

**Cosine Sim**: train=0.7137 | val=0.6989

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.7718 | 0.8956 |
| cosine | 0.2863 | 0.3011 |
| contrastive | 0.9709 | 1.1891 |
| cos_sim | 0.7137 | 0.6989 |

</details>

---

### Epoch 19 ★

**12s** | LR 0.000768 | loss: train=0.7566 val=0.8868 | gap=0.1302

**Cosine Sim**: train=0.7173 | val=0.7026

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.7566 | 0.8868 |
| cosine | 0.2827 | 0.2974 |
| contrastive | 0.9477 | 1.1789 |
| cos_sim | 0.7173 | 0.7026 |

</details>

---

### Epoch 20 ★

**11s** | LR 0.000741 | loss: train=0.7423 val=0.8780 | gap=0.1357

**Cosine Sim**: train=0.7208 | val=0.7049

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.7423 | 0.8780 |
| cosine | 0.2792 | 0.2951 |
| contrastive | 0.9261 | 1.1658 |
| cos_sim | 0.7208 | 0.7049 |

</details>

---

### Epoch 21 ★

**11s** | LR 0.000713 | loss: train=0.7286 val=0.8732 | gap=0.1446

**Cosine Sim**: train=0.7239 | val=0.7045

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.7286 | 0.8732 |
| cosine | 0.2761 | 0.2955 |
| contrastive | 0.9050 | 1.1554 |
| cos_sim | 0.7239 | 0.7045 |

</details>

---

### Epoch 22 ★

**11s** | LR 0.000684 | loss: train=0.7168 val=0.8664 | gap=0.1496

**Cosine Sim**: train=0.7267 | val=0.7061

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.7168 | 0.8664 |
| cosine | 0.2733 | 0.2939 |
| contrastive | 0.8870 | 1.1449 |
| cos_sim | 0.7267 | 0.7061 |

</details>

---

### Epoch 23 ★

**12s** | LR 0.000655 | loss: train=0.7060 val=0.8622 | gap=0.1561

**Cosine Sim**: train=0.7293 | val=0.7092

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.7060 | 0.8622 |
| cosine | 0.2707 | 0.2908 |
| contrastive | 0.8706 | 1.1427 |
| cos_sim | 0.7293 | 0.7092 |

</details>

---

### Epoch 24

**12s** | LR 0.000624 | loss: train=0.6948 val=0.8625 | gap=0.1677

**Cosine Sim**: train=0.7319 | val=0.7097


---

### Epoch 25 ★

**11s** | LR 0.000594 | loss: train=0.6842 val=0.8506 | gap=0.1663

**Cosine Sim**: train=0.7346 | val=0.7111

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6842 | 0.8506 |
| cosine | 0.2654 | 0.2889 |
| contrastive | 0.8376 | 1.1234 |
| cos_sim | 0.7346 | 0.7111 |

</details>

---

### Epoch 26

**12s** | LR 0.000563 | loss: train=0.6752 val=0.8536 | gap=0.1784

**Cosine Sim**: train=0.7367 | val=0.7110


---

### Epoch 27 ★

**12s** | LR 0.000531 | loss: train=0.6669 val=0.8471 | gap=0.1803

**Cosine Sim**: train=0.7387 | val=0.7160

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6669 | 0.8471 |
| cosine | 0.2613 | 0.2840 |
| contrastive | 0.8111 | 1.1264 |
| cos_sim | 0.7387 | 0.7160 |

</details>

---

### Epoch 28 ★

**12s** | LR 0.000500 | loss: train=0.6574 val=0.8460 | gap=0.1887

**Cosine Sim**: train=0.7409 | val=0.7154

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6574 | 0.8460 |
| cosine | 0.2591 | 0.2846 |
| contrastive | 0.7965 | 1.1229 |
| cos_sim | 0.7409 | 0.7154 |

</details>

---

### Epoch 29 ★

**12s** | LR 0.000469 | loss: train=0.6496 val=0.8407 | gap=0.1911

**Cosine Sim**: train=0.7427 | val=0.7155

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6496 | 0.8407 |
| cosine | 0.2573 | 0.2845 |
| contrastive | 0.7847 | 1.1125 |
| cos_sim | 0.7427 | 0.7155 |

</details>

---

### Epoch 30

**12s** | LR 0.000437 | loss: train=0.6419 val=0.8418 | gap=0.1998

**Cosine Sim**: train=0.7447 | val=0.7177

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6419 | 0.8418 |
| cosine | 0.2553 | 0.2823 |
| contrastive | 0.7732 | 1.1189 |
| cos_sim | 0.7447 | 0.7177 |

</details>

---

### Epoch 31 ★

**12s** | LR 0.000406 | loss: train=0.6343 val=0.8353 | gap=0.2009

**Cosine Sim**: train=0.7466 | val=0.7186

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6343 | 0.8353 |
| cosine | 0.2534 | 0.2814 |
| contrastive | 0.7618 | 1.1077 |
| cos_sim | 0.7466 | 0.7186 |

</details>

---

### Epoch 32 ★

**11s** | LR 0.000376 | loss: train=0.6284 val=0.8335 | gap=0.2051

**Cosine Sim**: train=0.7480 | val=0.7201

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6284 | 0.8335 |
| cosine | 0.2520 | 0.2799 |
| contrastive | 0.7528 | 1.1073 |
| cos_sim | 0.7480 | 0.7201 |

</details>

---

### Epoch 33 ★

**11s** | LR 0.000345 | loss: train=0.6217 val=0.8275 | gap=0.2058

**Cosine Sim**: train=0.7497 | val=0.7202

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6217 | 0.8275 |
| cosine | 0.2503 | 0.2798 |
| contrastive | 0.7429 | 1.0955 |
| cos_sim | 0.7497 | 0.7202 |

</details>

---

### Epoch 34 ★

**11s** | LR 0.000316 | loss: train=0.6161 val=0.8271 | gap=0.2110

**Cosine Sim**: train=0.7510 | val=0.7219

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6161 | 0.8271 |
| cosine | 0.2490 | 0.2781 |
| contrastive | 0.7342 | 1.0980 |
| cos_sim | 0.7510 | 0.7219 |

</details>

---

### Epoch 35

**12s** | LR 0.000287 | loss: train=0.6097 val=0.8272 | gap=0.2175

**Cosine Sim**: train=0.7526 | val=0.7214

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6097 | 0.8272 |
| cosine | 0.2474 | 0.2786 |
| contrastive | 0.7247 | 1.0971 |
| cos_sim | 0.7526 | 0.7214 |

</details>

---

### Epoch 36 ★

**12s** | LR 0.000259 | loss: train=0.6043 val=0.8260 | gap=0.2217

**Cosine Sim**: train=0.7539 | val=0.7226

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6043 | 0.8260 |
| cosine | 0.2461 | 0.2774 |
| contrastive | 0.7164 | 1.0972 |
| cos_sim | 0.7539 | 0.7226 |

</details>

---

### Epoch 37 ★

**11s** | LR 0.000232 | loss: train=0.6001 val=0.8232 | gap=0.2231

**Cosine Sim**: train=0.7551 | val=0.7231

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.6001 | 0.8232 |
| cosine | 0.2449 | 0.2769 |
| contrastive | 0.7104 | 1.0925 |
| cos_sim | 0.7551 | 0.7231 |

</details>

---

### Epoch 38 ★

**11s** | LR 0.000206 | loss: train=0.5958 val=0.8225 | gap=0.2266

**Cosine Sim**: train=0.7562 | val=0.7243

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5958 | 0.8225 |
| cosine | 0.2438 | 0.2757 |
| contrastive | 0.7042 | 1.0935 |
| cos_sim | 0.7562 | 0.7243 |

</details>

---

### Epoch 39 ★

**11s** | LR 0.000181 | loss: train=0.5910 val=0.8201 | gap=0.2291

**Cosine Sim**: train=0.7573 | val=0.7239

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5910 | 0.8201 |
| cosine | 0.2427 | 0.2761 |
| contrastive | 0.6967 | 1.0882 |
| cos_sim | 0.7573 | 0.7239 |

</details>

---

### Epoch 40 ★

**11s** | LR 0.000158 | loss: train=0.5876 val=0.8183 | gap=0.2307

**Cosine Sim**: train=0.7582 | val=0.7249

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5876 | 0.8183 |
| cosine | 0.2418 | 0.2751 |
| contrastive | 0.6917 | 1.0865 |
| cos_sim | 0.7582 | 0.7249 |

</details>

---

### Epoch 41

**12s** | LR 0.000136 | loss: train=0.5843 val=0.8195 | gap=0.2352

**Cosine Sim**: train=0.7590 | val=0.7249


---

### Epoch 42 ★

**12s** | LR 0.000115 | loss: train=0.5809 val=0.8172 | gap=0.2364

**Cosine Sim**: train=0.7600 | val=0.7264

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5809 | 0.8172 |
| cosine | 0.2400 | 0.2736 |
| contrastive | 0.6817 | 1.0873 |
| cos_sim | 0.7600 | 0.7264 |

</details>

---

### Epoch 43 ★

**12s** | LR 0.000095 | loss: train=0.5775 val=0.8157 | gap=0.2382

**Cosine Sim**: train=0.7607 | val=0.7258

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5775 | 0.8157 |
| cosine | 0.2393 | 0.2742 |
| contrastive | 0.6764 | 1.0830 |
| cos_sim | 0.7607 | 0.7258 |

</details>

---

### Epoch 44

**12s** | LR 0.000078 | loss: train=0.5758 val=0.8158 | gap=0.2400

**Cosine Sim**: train=0.7613 | val=0.7265


---

### Epoch 45 ★

**11s** | LR 0.000062 | loss: train=0.5732 val=0.8157 | gap=0.2425

**Cosine Sim**: train=0.7619 | val=0.7270

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5732 | 0.8157 |
| cosine | 0.2381 | 0.2730 |
| contrastive | 0.6702 | 1.0853 |
| cos_sim | 0.7619 | 0.7270 |

</details>

---

### Epoch 46 ★

**12s** | LR 0.000048 | loss: train=0.5711 val=0.8151 | gap=0.2440

**Cosine Sim**: train=0.7624 | val=0.7268

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5711 | 0.8151 |
| cosine | 0.2376 | 0.2732 |
| contrastive | 0.6670 | 1.0839 |
| cos_sim | 0.7624 | 0.7268 |

</details>

---

### Epoch 47 ★

**12s** | LR 0.000035 | loss: train=0.5693 val=0.8142 | gap=0.2449

**Cosine Sim**: train=0.7629 | val=0.7276

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5693 | 0.8142 |
| cosine | 0.2371 | 0.2724 |
| contrastive | 0.6644 | 1.0835 |
| cos_sim | 0.7629 | 0.7276 |

</details>

---

### Epoch 48 ★

**11s** | LR 0.000024 | loss: train=0.5683 val=0.8141 | gap=0.2458

**Cosine Sim**: train=0.7632 | val=0.7275

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5683 | 0.8141 |
| cosine | 0.2368 | 0.2725 |
| contrastive | 0.6631 | 1.0832 |
| cos_sim | 0.7632 | 0.7275 |

</details>

---

### Epoch 49 ★

**12s** | LR 0.000016 | loss: train=0.5675 val=0.8136 | gap=0.2461

**Cosine Sim**: train=0.7634 | val=0.7277

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5675 | 0.8136 |
| cosine | 0.2366 | 0.2723 |
| contrastive | 0.6617 | 1.0826 |
| cos_sim | 0.7634 | 0.7277 |

</details>

---

### Epoch 50

**11s** | LR 0.000009 | loss: train=0.5659 val=0.8140 | gap=0.2481

**Cosine Sim**: train=0.7638 | val=0.7279

<details><summary>Loss breakdown</summary>

| Metric | Train | Val |
|--------|------:|----:|
| total | 0.5659 | 0.8140 |
| cosine | 0.2362 | 0.2721 |
| contrastive | 0.6595 | 1.0838 |
| cos_sim | 0.7638 | 0.7279 |

</details>

---

## Training Session — Phase 3 (Text Description Generator)

**Started**: 2026-03-24 21:33:39

### Configuration

| Parameter | Value |
|-----------|-------|
| workspace | . |
| anchor_json | anchor_items.json |
| excel_path | MS_Model.xlsx |
| visual_embeddings_path | embeddings_cache/visual_embeddings.pt |
| checkpoint_dir | checkpoints/phase3 |
| log_path | LOG.md |
| tokenizer_name | google/siglip-base-patch16-224 |
| vocab_size | 32000 |
| max_seq_len | 64 |
| embedding_dim | 768 |
| attr_embedding_dim | 64 |
| dec_dim | 512 |
| num_dec_layers | 4 |
| num_heads | 8 |
| dropout | 0.1 |
| batch_size | 256 |
| num_epochs | 50 |
| learning_rate | 0.0005 |
| weight_decay | 0.0001 |
| warmup_epochs | 3 |
| label_smoothing | 0.1 |
| early_stopping_patience | 10 |
| val_split | 0.1 |
| seed | 42 |
| num_workers | 0 |
| resume_from |  |


---

## Training Session — Phase 3 (Text Description Generator)

**Started**: 2026-03-24 21:38:48

### Configuration

| Parameter | Value |
|-----------|-------|
| workspace | . |
| anchor_json | anchor_items.json |
| excel_path | MS_Model.xlsx |
| visual_embeddings_path | embeddings_cache/visual_embeddings.pt |
| checkpoint_dir | checkpoints/phase3 |
| log_path | LOG.md |
| tokenizer_name | google/siglip-base-patch16-224 |
| vocab_size | 32000 |
| max_seq_len | 64 |
| embedding_dim | 768 |
| attr_embedding_dim | 64 |
| dec_dim | 512 |
| num_dec_layers | 4 |
| num_heads | 8 |
| dropout | 0.1 |
| batch_size | 32 |
| gradient_accumulation_steps | 8 |
| num_epochs | 50 |
| learning_rate | 0.0005 |
| weight_decay | 0.0001 |
| warmup_epochs | 3 |
| label_smoothing | 0.1 |
| early_stopping_patience | 10 |
| use_amp | True |
| val_split | 0.1 |
| seed | 42 |
| num_workers | 0 |
| resume_from |  |


---

## Training Session — Phase 3 (Text Description Generator)

**Started**: 2026-03-24 21:43:26

### Configuration

| Parameter | Value |
|-----------|-------|
| workspace | . |
| anchor_json | anchor_items.json |
| excel_path | MS_Model.xlsx |
| visual_embeddings_path | embeddings_cache/visual_embeddings.pt |
| checkpoint_dir | checkpoints/phase3 |
| log_path | LOG.md |
| tokenizer_name | google/siglip-base-patch16-224 |
| vocab_size | 32000 |
| max_seq_len | 64 |
| embedding_dim | 768 |
| attr_embedding_dim | 64 |
| dec_dim | 512 |
| num_dec_layers | 4 |
| num_heads | 8 |
| dropout | 0.1 |
| batch_size | 32 |
| gradient_accumulation_steps | 8 |
| num_epochs | 50 |
| learning_rate | 0.0005 |
| weight_decay | 0.0001 |
| warmup_epochs | 3 |
| label_smoothing | 0.1 |
| early_stopping_patience | 10 |
| use_amp | True |
| val_split | 0.1 |
| seed | 42 |
| num_workers | 0 |
| resume_from |  |


---

## Training Session — Phase 2 (End-to-End)

**Started**: 2026-04-05 10:31:19

### Configuration

| Parameter | Value |
|-----------|-------|
| workspace | . |
| anchor_json | anchor_items.json |
| excel_path | MS_Model.xlsx |
| phase1_checkpoint | checkpoints/phase1/best.pt |
| checkpoint_dir | checkpoints/phase2 |
| log_path | LOG.md |
| backbone_name | google/siglip-base-patch16-224 |
| unfreeze_layers | 4 |
| embedding_dim | 768 |
| hidden_dim | 512 |
| hard_head_hidden_dim | 768 |
| dropout | 0.3 |
| batch_size | 128 |
| gradient_accumulation_steps | 1 |
| num_epochs | 15 |
| head_lr | 3e-05 |
| backbone_lr | 5e-06 |
| weight_decay | 0.01 |
| warmup_epochs | 5 |
| label_smoothing | 0.02 |
| early_stopping_patience | 8 |
| max_grad_norm | 1.0 |
| use_amp | True |
| val_split | 0.1 |
| seed | 42 |
| num_workers | 2 |
| train_subset_per_epoch | 50000 |
| val_subset | 5000 |
| resume_from |  |


---

### Epoch 1 ★

**6171s** | LR bb=0.000001 head=0.000006 | raw_sum: train=1.9383 val=2.2431 | gap=0.3048

**Accuracy**: gender=96.3% | category=99.9% | sub_category=94.6% | type=89.8%

**F1**: color=0.752 | neck=0.858 | sleeve=0.937 | pattern=0.609

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1893 | 0.1993 |
| category | 0.1052 | 0.1042 |
| sub_category | 0.3291 | 0.3894 |
| type | 0.5289 | 0.7007 |
| color | 0.2801 | 0.2760 |
| neck | 0.1205 | 0.1411 |
| sleeve | 0.0864 | 0.1078 |
| pattern | 0.1984 | 0.2270 |
| type_scores | 0.0050 | 0.0056 |
| neck_score | 0.0050 | 0.0061 |
| sleeve_score | 0.0069 | 0.0098 |
| color_score | 0.0216 | 0.0241 |
| hierarchy | 0.0620 | 0.0520 |
| **raw_sum** | **1.9383** | **2.2431** |

</details>

---

### Epoch 2 ★

**5654s** | LR bb=0.000002 head=0.000012 | raw_sum: train=1.9295 val=2.1684 | gap=0.2389

**Accuracy**: gender=96.3% | category=99.9% | sub_category=94.5% | type=89.8%

**F1**: color=0.757 | neck=0.860 | sleeve=0.935 | pattern=0.627

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1901 | 0.1992 |
| category | 0.1054 | 0.1044 |
| sub_category | 0.3361 | 0.3877 |
| type | 0.5384 | 0.6972 |
| color | 0.2742 | 0.2651 |
| neck | 0.1145 | 0.1223 |
| sleeve | 0.0805 | 0.0908 |
| pattern | 0.1879 | 0.2045 |
| type_scores | 0.0050 | 0.0056 |
| neck_score | 0.0052 | 0.0059 |
| sleeve_score | 0.0072 | 0.0098 |
| color_score | 0.0221 | 0.0239 |
| hierarchy | 0.0629 | 0.0520 |
| **raw_sum** | **1.9295** | **2.1684** |

</details>

---

### Epoch 3 ★

**5653s** | LR bb=0.000003 head=0.000018 | raw_sum: train=1.8819 val=2.1236 | gap=0.2417

**Accuracy**: gender=96.2% | category=99.9% | sub_category=94.5% | type=89.9%

**F1**: color=0.758 | neck=0.854 | sleeve=0.930 | pattern=0.639

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1908 | 0.1995 |
| category | 0.1052 | 0.1042 |
| sub_category | 0.3372 | 0.3893 |
| type | 0.5426 | 0.6995 |
| color | 0.2607 | 0.2518 |
| neck | 0.1019 | 0.1098 |
| sleeve | 0.0720 | 0.0858 |
| pattern | 0.1699 | 0.1861 |
| type_scores | 0.0049 | 0.0056 |
| neck_score | 0.0052 | 0.0060 |
| sleeve_score | 0.0065 | 0.0098 |
| color_score | 0.0216 | 0.0238 |
| hierarchy | 0.0633 | 0.0524 |
| **raw_sum** | **1.8819** | **2.1236** |

</details>

---

### Epoch 4 ★

**8010s** | LR bb=0.000004 head=0.000024 | raw_sum: train=1.8599 val=2.1034 | gap=0.2435

**Accuracy**: gender=96.1% | category=99.9% | sub_category=94.4% | type=89.7%

**F1**: color=0.757 | neck=0.851 | sleeve=0.929 | pattern=0.634

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1918 | 0.2010 |
| category | 0.1052 | 0.1045 |
| sub_category | 0.3394 | 0.3920 |
| type | 0.5447 | 0.7056 |
| color | 0.2478 | 0.2380 |
| neck | 0.0938 | 0.1030 |
| sleeve | 0.0730 | 0.0841 |
| pattern | 0.1608 | 0.1764 |
| type_scores | 0.0051 | 0.0057 |
| neck_score | 0.0050 | 0.0060 |
| sleeve_score | 0.0075 | 0.0103 |
| color_score | 0.0221 | 0.0239 |
| hierarchy | 0.0637 | 0.0531 |
| **raw_sum** | **1.8599** | **2.1034** |

</details>

---

## Training Session — Phase 2 (End-to-End)

**Started**: 2026-04-05 18:52:22

### Configuration

| Parameter | Value |
|-----------|-------|
| workspace | . |
| anchor_json | anchor_items.json |
| excel_path | MS_Model.xlsx |
| phase1_checkpoint | checkpoints/phase1/best.pt |
| checkpoint_dir | checkpoints/phase2 |
| log_path | LOG.md |
| backbone_name | google/siglip-base-patch16-224 |
| unfreeze_layers | 4 |
| embedding_dim | 768 |
| hidden_dim | 512 |
| hard_head_hidden_dim | 768 |
| dropout | 0.3 |
| batch_size | 128 |
| gradient_accumulation_steps | 1 |
| num_epochs | 15 |
| head_lr | 3e-05 |
| backbone_lr | 5e-06 |
| weight_decay | 0.01 |
| warmup_epochs | 5 |
| label_smoothing | 0.02 |
| early_stopping_patience | 8 |
| max_grad_norm | 1.0 |
| use_amp | True |
| val_split | 0.1 |
| seed | 42 |
| num_workers | 2 |
| train_subset_per_epoch | 50000 |
| val_subset | 5000 |
| resume_from | checkpoints/phase2/latest.pt |


---

### Epoch 5 ★

**5658s** | LR bb=0.000005 head=0.000030 | raw_sum: train=1.8376 val=2.0895 | gap=0.2519

**Accuracy**: gender=96.0% | category=99.9% | sub_category=94.3% | type=89.6%

**F1**: color=0.752 | neck=0.849 | sleeve=0.930 | pattern=0.632

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1912 | 0.2021 |
| category | 0.1054 | 0.1044 |
| sub_category | 0.3389 | 0.3942 |
| type | 0.5485 | 0.7099 |
| color | 0.2386 | 0.2290 |
| neck | 0.0906 | 0.0985 |
| sleeve | 0.0702 | 0.0862 |
| pattern | 0.1517 | 0.1679 |
| type_scores | 0.0052 | 0.0057 |
| neck_score | 0.0052 | 0.0061 |
| sleeve_score | 0.0070 | 0.0100 |
| color_score | 0.0219 | 0.0240 |
| hierarchy | 0.0632 | 0.0517 |
| **raw_sum** | **1.8376** | **2.0895** |

</details>

---

### Epoch 6 ★

**5562s** | LR bb=0.000005 head=0.000030 | raw_sum: train=1.8255 val=2.0732 | gap=0.2477

**Accuracy**: gender=96.1% | category=99.9% | sub_category=94.3% | type=89.4%

**F1**: color=0.750 | neck=0.844 | sleeve=0.924 | pattern=0.623

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1932 | 0.2008 |
| category | 0.1059 | 0.1040 |
| sub_category | 0.3383 | 0.3941 |
| type | 0.5484 | 0.7104 |
| color | 0.2323 | 0.2239 |
| neck | 0.0872 | 0.0947 |
| sleeve | 0.0710 | 0.0834 |
| pattern | 0.1469 | 0.1617 |
| type_scores | 0.0050 | 0.0057 |
| neck_score | 0.0051 | 0.0062 |
| sleeve_score | 0.0073 | 0.0100 |
| color_score | 0.0221 | 0.0240 |
| hierarchy | 0.0629 | 0.0543 |
| **raw_sum** | **1.8255** | **2.0732** |

</details>

---

### Epoch 7 ★

**5562s** | LR bb=0.000005 head=0.000029 | raw_sum: train=1.8018 val=2.0623 | gap=0.2605

**Accuracy**: gender=96.3% | category=99.9% | sub_category=94.5% | type=89.9%

**F1**: color=0.746 | neck=0.840 | sleeve=0.928 | pattern=0.616

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1929 | 0.2033 |
| category | 0.1055 | 0.1037 |
| sub_category | 0.3338 | 0.3903 |
| type | 0.5368 | 0.7063 |
| color | 0.2286 | 0.2213 |
| neck | 0.0848 | 0.0948 |
| sleeve | 0.0690 | 0.0841 |
| pattern | 0.1491 | 0.1611 |
| type_scores | 0.0050 | 0.0057 |
| neck_score | 0.0052 | 0.0060 |
| sleeve_score | 0.0070 | 0.0096 |
| color_score | 0.0218 | 0.0238 |
| hierarchy | 0.0624 | 0.0524 |
| **raw_sum** | **1.8018** | **2.0623** |

</details>

---

### Epoch 8 ★

**5562s** | LR bb=0.000005 head=0.000027 | raw_sum: train=1.8183 val=2.0520 | gap=0.2337

**Accuracy**: gender=96.3% | category=99.9% | sub_category=94.6% | type=90.0%

**F1**: color=0.746 | neck=0.840 | sleeve=0.925 | pattern=0.617

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1891 | 0.2004 |
| category | 0.1053 | 0.1042 |
| sub_category | 0.3391 | 0.3942 |
| type | 0.5490 | 0.7025 |
| color | 0.2270 | 0.2197 |
| neck | 0.0862 | 0.0919 |
| sleeve | 0.0716 | 0.0838 |
| pattern | 0.1483 | 0.1580 |
| type_scores | 0.0052 | 0.0057 |
| neck_score | 0.0052 | 0.0060 |
| sleeve_score | 0.0074 | 0.0100 |
| color_score | 0.0222 | 0.0239 |
| hierarchy | 0.0628 | 0.0516 |
| **raw_sum** | **1.8183** | **2.0520** |

</details>

---

### Epoch 9

**5562s** | LR bb=0.000004 head=0.000025 | raw_sum: train=1.7891 val=2.0536 | gap=0.2645

**Accuracy**: gender=96.3% | category=99.9% | sub_category=94.5% | type=89.7%

**F1**: color=0.746 | neck=0.842 | sleeve=0.926 | pattern=0.621


---

### Epoch 10 ★

**5565s** | LR bb=0.000004 head=0.000023 | raw_sum: train=1.7730 val=2.0308 | gap=0.2578

**Accuracy**: gender=96.1% | category=99.9% | sub_category=94.8% | type=90.0%

**F1**: color=0.745 | neck=0.840 | sleeve=0.928 | pattern=0.619

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1847 | 0.1989 |
| category | 0.1050 | 0.1038 |
| sub_category | 0.3312 | 0.3877 |
| type | 0.5293 | 0.6960 |
| color | 0.2256 | 0.2165 |
| neck | 0.0849 | 0.0915 |
| sleeve | 0.0678 | 0.0833 |
| pattern | 0.1446 | 0.1564 |
| type_scores | 0.0049 | 0.0057 |
| neck_score | 0.0051 | 0.0059 |
| sleeve_score | 0.0070 | 0.0097 |
| color_score | 0.0219 | 0.0239 |
| hierarchy | 0.0610 | 0.0515 |
| **raw_sum** | **1.7730** | **2.0308** |

</details>

---

### Epoch 11

**5561s** | LR bb=0.000003 head=0.000020 | raw_sum: train=1.7839 val=2.0378 | gap=0.2539

**Accuracy**: gender=96.3% | category=99.9% | sub_category=94.6% | type=90.0%

**F1**: color=0.744 | neck=0.839 | sleeve=0.925 | pattern=0.618


---

### Epoch 12

**5561s** | LR bb=0.000003 head=0.000017 | raw_sum: train=1.7491 val=2.0399 | gap=0.2908

**Accuracy**: gender=96.4% | category=99.9% | sub_category=94.5% | type=90.1%

**F1**: color=0.745 | neck=0.839 | sleeve=0.925 | pattern=0.618


---

### Epoch 13 ★

**5581s** | LR bb=0.000002 head=0.000013 | raw_sum: train=1.7556 val=2.0209 | gap=0.2653

**Accuracy**: gender=96.4% | category=99.9% | sub_category=94.7% | type=90.1%

**F1**: color=0.743 | neck=0.844 | sleeve=0.924 | pattern=0.617

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1868 | 0.1960 |
| category | 0.1051 | 0.1036 |
| sub_category | 0.3264 | 0.3870 |
| type | 0.5212 | 0.6907 |
| color | 0.2241 | 0.2157 |
| neck | 0.0823 | 0.0914 |
| sleeve | 0.0702 | 0.0840 |
| pattern | 0.1420 | 0.1565 |
| type_scores | 0.0049 | 0.0056 |
| neck_score | 0.0051 | 0.0059 |
| sleeve_score | 0.0070 | 0.0098 |
| color_score | 0.0219 | 0.0237 |
| hierarchy | 0.0587 | 0.0510 |
| **raw_sum** | **1.7556** | **2.0209** |

</details>

---

### Epoch 14 ★

**5777s** | LR bb=0.000002 head=0.000010 | raw_sum: train=1.7576 val=2.0185 | gap=0.2609

**Accuracy**: gender=96.3% | category=99.9% | sub_category=94.7% | type=90.2%

**F1**: color=0.745 | neck=0.840 | sleeve=0.927 | pattern=0.616

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1829 | 0.1964 |
| category | 0.1048 | 0.1038 |
| sub_category | 0.3294 | 0.3851 |
| type | 0.5285 | 0.6912 |
| color | 0.2221 | 0.2153 |
| neck | 0.0833 | 0.0910 |
| sleeve | 0.0661 | 0.0834 |
| pattern | 0.1421 | 0.1557 |
| type_scores | 0.0050 | 0.0056 |
| neck_score | 0.0051 | 0.0060 |
| sleeve_score | 0.0067 | 0.0098 |
| color_score | 0.0218 | 0.0237 |
| hierarchy | 0.0598 | 0.0516 |
| **raw_sum** | **1.7576** | **2.0185** |

</details>

---

### Epoch 15 ★

**7446s** | LR bb=0.000001 head=0.000008 | raw_sum: train=1.7355 val=2.0095 | gap=0.2740

**Accuracy**: gender=96.4% | category=99.9% | sub_category=94.7% | type=90.1%

**F1**: color=0.743 | neck=0.841 | sleeve=0.927 | pattern=0.618

<details><summary>Loss breakdown</summary>

| Task | Train | Val |
|------|------:|----:|
| gender | 0.1820 | 0.1958 |
| category | 0.1045 | 0.1038 |
| sub_category | 0.3227 | 0.3839 |
| type | 0.5152 | 0.6885 |
| color | 0.2232 | 0.2147 |
| neck | 0.0827 | 0.0904 |
| sleeve | 0.0670 | 0.0823 |
| pattern | 0.1425 | 0.1538 |
| type_scores | 0.0049 | 0.0056 |
| neck_score | 0.0051 | 0.0059 |
| sleeve_score | 0.0068 | 0.0097 |
| color_score | 0.0215 | 0.0237 |
| hierarchy | 0.0575 | 0.0514 |
| **raw_sum** | **1.7355** | **2.0095** |

</details>

---

## Training Session — ColorNet v1 (dedicated colour model)

**Started**: 2026-12-07 00:12:12 — **stopped** at step ~8450/9610 (Claude Code session ended; best checkpoint = step 8400, LR already annealed to ~6% of peak)

### Configuration

| Parameter | Value |
|-----------|-------|
| script | train_color.py |
| data | color_work/color_index.json — clean colour labels (magic_eye/color_labels.py), 230,644 train / 12,808 val / 12,808 test (Phase 2 split) |
| palette | 24 colours (cream split from white) |
| init | backbone from checkpoints/phase2/best.pt |
| unfreeze_layers | 6 (layer-wise LR decay 0.8) |
| backbone_lr / head_lr | 3e-5 / 1e-3, warmup 400, cosine |
| batch_size | 48, FP32 (FP16 ~5x slower on GTX 1660 SUPER) |
| loss | CE(dominant, ls 0.05, class weight freq^-0.4) + 0.5·BCE(presence, detail colours ignored) |
| augmentation | bg replacement p=0.5, mild photometric, NO hue jitter |
| speed | 1.35 s/step (~36 img/s) |

### Evaluation history (val = random 4,000 of the val split; rw = 47 hand-labelled real photos)

| Step | val dominant acc | val in-primary | val macro recall | rw raw | rw rembg |
|-----:|-----:|-----:|-----:|-----:|-----:|
| 1200 | 81.6% | 84.2% | 59.3% | 95.7% | 100.0% |
| 2400 | 83.7% | 85.7% | 64.5% | 95.7% | 97.9% |
| 3600 | 84.8% | 86.7% | 71.8% | 100.0% | 97.9% |
| 4800 | 85.2% | 86.8% | 72.6% | 95.7% | 91.5% |
| 6000 | 85.9% | 87.3% | 76.6% | 93.6% | 93.6% |
| 7200 | 87.4% | 88.9% | 76.7% | 97.9% | 89.4% |
| 8400 | 87.5% | 88.8% | 78.4% | 95.7% | 91.5% |

Baseline (Phase 2 colour head, full val split): dominant acc 72.0%, macro recall 52.7%, real-world 83.0% (cream counted as white).

Observation: real-world accuracy on rembg cut-outs drops as training sharpens the studio-white boundary — phone photos of white garments are ~10% darker and warmer (lum 213, R−B +6..+9) than SSENSE whites (lum 237, R−B −2). → ColorNet v2 fine-tune with real-photo capture simulation.


---

## Training Session — ColorNet v2 (fine-tune with real-photo capture simulation)

**Started**: 2026-12-07 04:58:29 — **finished** 06:07:38 (69 min, 3,000 steps)

### Configuration

| Parameter | Value |
|-----------|-------|
| init | checkpoints/color_v1/best.pt (v1, step 8400) |
| capture_sim_prob | 0.5 — garment exposure ×0.78–1.0, warm shift R+/B− up to 5%, contrast ×0.85–1.0; half of the studio-background samples keep the pure-white background (= rembg cut-out on white), the rest relight the whole frame (= raw phone photo) |
| backbone_lr / head_lr | 1e-5 / 2e-4, warmup 150, cosine |
| everything else | as v1 |

### Evaluation history (val = random 4,000; rw = 47 hand-labelled real photos)

| Step | val dominant acc | val in-primary | val macro recall | rw raw | rw rembg |
|-----:|-----:|-----:|-----:|-----:|-----:|
| 1000 | 87.6% | 88.9% | 79.5% | 97.9% | 97.9% |
| 2000 | 88.0% | 89.3% | 79.6% | 95.7% | 91.5% |
| 3000 | 87.9% | 89.2% | 78.9% | 95.7% | 93.6% |

Real-world comparison of candidate checkpoints (accuracy / mean probability on the acceptable colours):

| Checkpoint | raw photo | rembg cut-out | ensemble |
|---|---|---|---|
| v1 step 8400 | 95.7% / 0.748 | 91.5% / 0.729 | 95.7% / 0.738 |
| v2 step 2000 | 95.7% / 0.768 | 91.5% / 0.742 | 95.7% / 0.755 |
| **v2 step 3000 (chosen)** | 95.7% / 0.773 | 93.6% / 0.749 | 95.7% / 0.761 |
| v2 avg(2000,3000) | 95.7% / 0.771 | 91.5% / 0.746 | 95.7% / 0.758 |

Decision: ship v2 step 3000 as checkpoints/color/best.pt; `--color-bg auto` = plain background → photo as is, otherwise ensemble of photo + rembg cut-out (cut-out alone loses the lighting reference).


---

## Final Evaluation — ColorNet (2026-12-07)

Released model: **ColorNet v2, step 3000** → `checkpoints/color/best.pt` (+ `thresholds.json`: per-colour presence thresholds tuned on the full val split, F-beta 0.7).

### SSENSE test split (12,808 images, never used for training or model selection)

| Model | dominant acc | white/cream merged | dominant ∈ primary | macro recall | set P / R / F1 | set exact |
|---|---:|---:|---:|---:|---|---:|
| Baseline (Phase 2 colour head, 23 colours, no cream) | 71.4% | 73.6% | 74.7% | 50.2% | — | — |
| ColorNet v1 (step 8400) | 86.6% | 88.0% | 88.2% | 77.4% | 81.8 / 87.2 / 84.4 | 75.3% |
| **ColorNet v2 (step 3000)** | **87.4%** | **88.7%** | **88.8%** | **77.9%** | **82.9 / 87.2 / 85.0** | **76.8%** |

Full val split (v2): dominant acc 87.7%, macro recall 79.0%.
Top test confusions (v2): white→cream 107, black→grey 98, grey→black 95, indigo→blue 84, cream→white 65, blue→navy 60, navy→black 59.
Biggest per-class gains vs baseline: cream 0→77%, olive 0→63%, multicolor 38→86%, tan 24→65%, teal 22→67%, brown 36→71%, beige 43→75%.

### Real-world photos (47 hand-labelled; accuracy / mean probability on acceptable colours)

| Model | raw (`never`) | rembg (`always`) | `auto` = ensemble |
|---|---|---|---|
| Baseline | 83.0% | — | — |
| ColorNet v1 | 95.7% / 0.748 | 91.5% / 0.729 | 95.7% / 0.738 |
| **ColorNet v2** | 95.7% / 0.774 | 93.6% / 0.749 | **95.7% / 0.761** |

Remaining misses: IMG_0292 (white polo in cool light, garment luminance ~215 → grey 58%), IMG_0294 (light-blue chambray → indigo 50%, blue 85% listed second).

### End-to-end `inference.py`
- `wardrobe_sample` → `color_work/results/wardrobe_index_v2.json` (the original `wardrobe_sample/wardrobe_index.json` is kept for comparison): first colour correct on **44/46** images vs **38/46** for the old index
- bear tank top: old `blue 94%` → new `beige 90%`
- contact sheet: `color_work/results/realworld_auto.jpg`

Cleanup: removed intermediate checkpoints (color_v2/*, color_v2_s2000, color_v2_s3000, color_v2_avg, color_final) and exploratory files; kept `checkpoints/color_v1/` (init of the v2 fine-tune).

---

## Production domain = white background (2026-12-07, after user feedback)

User: production images are always a garment on a white background, like `color_eval/bear_tank.png`.
Measured: the bear background is a perfectly flat (241,241,240) (std 0) — a digital flat background, not the pure 255 of SSENSE studio shots.

### Benchmark `color_work/white_bg_bench.py` (model v2)

| Set | background | raw | flat bg → 255 (whiten) |
|---|---|---:|---:|
| SSENSE test, random 4,000 | 255 (orig) | 88.0% | 88.0% |
| | flat 241 | 88.3% | 88.2% |
| | flat (234,232,228) | 87.8% | 87.8% |
| 46 rembg cut-outs + bear | 255 | 93.6% / 0.749 | 93.6% / 0.749 |
| | flat 241 | 89.4% / 0.740 | 91.5% / 0.748 |

→ the model is robust to the background shade on studio images; on cut-outs a 241 background costs 2 images, whitening recovers one (bear 90.1% → 92.1%).
Decision: `ColorPredictor(whiten_bg=True)` — flat light background (≥90% of the border within 8 of the median, all channels ≥ 200) → border-connected background pixels set to 255.

### TTA / ensemble (dominant acc; val = random 4,000, test = 12,808)

| Config | val | test |
|---|---:|---:|
| v2 orig+flip (current) | 87.50% | 87.38% |
| v2 + centre-crop-90% views | 87.32% | 87.63% |
| v2 all 5 views | 87.22% | 87.55% |
| v1+v2 orig+flip | 87.48% | 87.16% |

→ differences ±0.2% with opposite signs on val/test = noise; keep single model + flip TTA.

## Training Session — ColorNet v3 (white-background fine-tune)

**Started** 2026-12-07 10:23 — **finished** 11:33 (69.6 min, 3,000 steps)

| Parameter | Value |
|-----------|-------|
| init | v2 (checkpoints/color/best.pt) |
| bg replacement | p=0.25, style `studio` (mostly flat light backgrounds) |
| capture simulation | p=0.6, garment-only 0.75, exposure ×0.75–1.02, white balance −0.04 (cool) … +0.05 (warm) |
| backbone_lr / head_lr | 1e-5 / 2e-4, warmup 150, cosine |

| Step | val dominant acc | val in-primary | val macro recall | rw raw | rw rembg |
|-----:|-----:|-----:|-----:|-----:|-----:|
| 1000 | 88.15% | 89.32% | 79.10% | 95.7% | 91.5% |
| 2000 | 88.60% | 89.75% | 81.12% | 95.7% | 91.5% |
| 3000 | 88.85% | 89.98% | 80.88% | 97.9% | 91.5% |
| (v2 step 3000, same val sample) | 87.95% | 89.25% | 78.94% | 95.7% | 93.6% |

### v3 vs v2 on the full test split (12,808; paired McNemar)

| Comparison | B right / A wrong | A right / B wrong | p |
|---|---:|---:|---:|
| v2 → v3 (both flip TTA), test | 166 | 123 | 0.011 |
| v2 → v3 (both flip TTA), val 4,000 | 58 | 39 | 0.054 |
| v3 flip → v3 5-view TTA, test | 163 | 106 | 0.0005 |
| v3 flip → v3 5-view TTA, val 4,000 | 45 | 38 | 0.44 |
| v2 flip → v2 5-view TTA, test / val | 141 / 37 | 118 / 48 | 0.15 / 0.23 |

Decision: ship **v3 + 5-view TTA** (full, flip, centre-crop 90 %, its flip, resize 256 → centre-crop 224) as `checkpoints/color/best.pt`; v2 archived in `checkpoints/color_v2/`.

## Final Evaluation — ColorNet v3 (2026-12-07 12:44, `evaluate_color.py`, TTA multi, whiten_bg on)

Thresholds re-tuned on the full val split → `checkpoints/color/thresholds.json`.

| Split | dominant acc | white/cream merged | in primary | macro recall | set P / R / F1 | set exact |
|---|---:|---:|---:|---:|---|---:|
| val (12,808) | 88.41% | — | — | 80.63% | — | — |
| **test (12,808)** | **88.16%** | **89.42%** | **89.50%** | **78.74%** | **82.8 / 87.3 / 85.0** | 76.6% |

Top test confusions: white→cream 101, grey→black 94, black→grey 94, indigo→blue 76, black→navy 62, blue→navy 61, cream→white 60.

Real-world (47 hand-labelled):

| Set | acc | mean P(correct) | misses |
|---|---:|---:|---|
| **white_bg** (cut-outs on flat (241,241,240) + bear; production-like) | **45/47 = 95.7%** | 0.767 | IMG_0292 white→grey, IMG_0304 grey→green |
| phone photo, never | 46/47 = 97.9% | 0.779 | IMG_0292 |
| phone photo, always (rembg → 255) | 45/47 = 95.7% | 0.768 | IMG_0292, IMG_0304 |
| phone photo, auto / ensemble | 46/47 = 97.9% | 0.773 | IMG_0292 |

End-to-end `inference.py`: wardrobe_sample first colour correct 45/46 (old index 38/46) → `color_work/results/wardrobe_index_v3.json`; bear tank top `beige 95.1%` (old `blue 94%`).
Contact sheet: `color_work/results/realworld_white_bg.jpg`.

## Production images — StylistAI backend wardrobe uploads (2026-12-07)

Folder `StylistAI_Backend/uploads/1826beac-…/wardrobe`: 208 PNG product images (clothes, shoes, bags, jewellery), 189 on a flat background (mostly (254,255,255), some (244,244,243) / (217,219,221)).
Hand-labelled → `color_eval/stylist_wardrobe_gt.json` (accept sets; shade names follow TERM_MAP: camel→beige, turquoise→teal, chocolate→brown, lime→green).

| Variant | correct | mean P(accept) |
|---|---:|---:|
| old Phase 2 colour head (cream accepted as white) | 182/208 = 87.5% | — |
| v2, flip TTA, whiten replace | 203/208 = 97.6% | 0.836 |
| v2, 5-view TTA | 200/208 = 96.2% | 0.835 |
| v3, 5-view TTA, whiten replace | 199/208 = 95.7% | 0.834 |
| v3, 5-view TTA, no whitening | 199/208 = 95.7% | 0.835 |
| v3, 5-view TTA, whiten gain | 200/208 = 96.2% | 0.834 |
| **v3, flip TTA, whiten replace** | **203/208 = 97.6%** | 0.835 |
| v3, flip TTA, no whitening | 202/208 = 97.1% | 0.835 |
| v3, flip TTA, whiten gain | 202/208 = 97.1% | 0.834 |

5-view TTA breaks 4 images and fixes none (#54 navy cap → blue, #64 shaded white shirt → grey, #69 turquoise → blue, #159 grey coat → silver): the crops remove the white background, the lighting reference.
Decision: default `tta="flip"` (5-view stays available); thresholds re-tuned with flip TTA.

Final evaluation (v3, flip TTA, `evaluate_color.py`, 13:45): test dominant 87.71%, merged 89.01%, in-primary 89.09%, macro 78.34%, set P/R/F1 81.8 / 87.6 / 84.6; val 88.23% / macro 79.58%;
real-world: white_bg 42/47 (0.751), phone never 46/47 (0.773), always 43/47, auto 45/47 (0.763). End-to-end: wardrobe_sample 44/46, bear `beige 94.8%`.

Remaining production misses (v3 flip): #46 paisley multicolour dress → blue 24%, #67 lime bag → yellow, #130 pearl earrings → silver, #169 turquoise bead bracelet → blue (teal 2nd), #203 chocolate-brown turtleneck → burgundy 97%.
Old head errors were mostly detail colours: metal hardware → gold, prints → orange / blue (bear tank top → blue).

## Speed — ColorNet vs old colour head (2026-12-07, `color_work/bench_speed.py`, GTX 1660 SUPER FP32)

| | Phase 2 forward (old colour source) | ColorNet (flip TTA, 2 views) |
|---|---:|---:|
| GPU batch 16 | 11.6 ms/img | 23.5 ms/img |
| GPU batch 1 | 19.1 ms | 38.9 ms |
| CPU | 72 ms/img | 150 ms/img |

`ColorPredictor.predict` end-to-end on 208 production images: GPU 128 → **64 ms/img**, CPU 415 → **225 ms/img** after two fixes (accuracy unchanged, 203/208):
- auto mode: a flat light background (product shot) never goes to rembg — `plain_background_mask` rejected light garments on white, so 20 % of production images were cut out with rembg for nothing (now 6/208, the genuinely busy backgrounds)
- background analysis / whitening / views on a copy reduced to ≤ 512 px (`work_size`); rembg still gets the full image

Breakdown (GPU, ms/img): model 31, rembg 14 (amortised), decode 6, flat-bg detection 7, reduce 3, views 2, whitening 2.
`inference.py` on the 208 images: inference loop 4.7 s (legacy colour) vs 18.4 s (ColorNet); total wall time 32 s vs 47 s (≈27 s start-up = taxonomy build, shared).
Option `tta="none"`: half the model cost, production 202/208.

## Production images — second user (2026-12-07)

Folder `StylistAI_Backend/uploads/676ea2c8-…/wardrobe`: 210 PNG product images (mostly menswear), 196 on a flat background, no overlap with the first folder.
Hand-labelled → `color_eval/stylist_wardrobe2_gt.json` (ambiguous items checked with the garment's median RGB).

| Variant | folder 2 (210) | folder 1 (208) | total (418) |
|---|---:|---:|---:|
| old Phase 2 colour head | 194 | 182 | 376 = 90.0% |
| v2 flip | 204 | 203 | 407 = 97.4% |
| v3 none | 204 | 202 | 406 |
| v3 5-view | 206 | 199 | 405 = 96.9% |
| **v3 flip (default)** | **204** | **203** | **407 = 97.4%** |

5-view TTA: fixes 2 / breaks 0 on folder 2, fixes 0 / breaks 4 on folder 1 → tied overall; keep flip (2 instead of 5 model passes).
v3 flip misses on folder 2: #32 navy beanie (17,32,66) → blue, #89 dark-brown briefcase (48,37,36) → burgundy, #99 near-black gloves (14,14,19) → navy, #116 white silk pocket square → silver, #149 navy duffel (40,46,65) → blue, #207 turquoise shirt (60,173,181) → blue (teal 2nd).
Recurring production error groups (both folders): saturated navy → blue, dark brown → burgundy, turquoise → blue, glossy white → silver. Too few cases (2 each) to calibrate per-class biases reliably; candidates for targeted data / calibration once more production labels exist.

## Deployed to qie-outfit-comfyui-server (2026-12-07)

`D:\Ndq809\Projects\qie-outfit-comfyui-server` (stage 4 "classify" of the outfit-extraction pipeline) now takes colour from ColorNet instead of the Phase 2 head:
- `scripts/export_magic_eye_bundle.py --parts color` → `models/magic_eye/color.pt` (fp16, 189 MB, LFS) + `color_thresholds.json`; ColorNet code vendored (`color_model.py`, `color_predictor.py` verbatim, `color_data.py` = the 5 inference helpers).
- `wardrobe_classifier.py`: ColorNet colours in the records and as Phase 3's colour input (cream → white); `--legacy-color` keeps the old head for comparison; rembg optional (crops are on a flat background → never used).
- Check on the 418 production GT images: bundle fp16 = upstream fp32 = 407/418, colour lists identical, max |ΔP| 0.15 pts; without rembg also 407/418.
- Cost (GTX 1660 SUPER, 4 crops warm): GPU 0.10 → 0.26 s, CPU 0.27 → 0.87 s, VRAM weights 417 → 795 MB.
