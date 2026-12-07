# Magic Eye — Development Checklist

## Phase 1: Classification Heads Training

### Setup & Infrastructure
- [x] Project structure (magic_eye/ package)
- [x] Configuration module (config.py)
- [x] Taxonomy builder (taxonomy.py) — label maps, hierarchy, scores
- [x] Dataset & data loader (dataset.py)

### Model & Training
- [x] Model architecture (model.py) — classification heads + hierarchy
- [x] Multi-task loss (losses.py) — uncertainty weighting
- [x] Training loop (trainer.py) — checkpoint, progress bar, LOG.md
- [x] Entry point (train_phase1.py)

### Validation
- [x] Smoke test (small subset)
- [ ] Full Phase 1 training
- [ ] Review training results in LOG.md

---

## Phase 2: End-to-End Fine-tuning
- [ ] Image data loader with augmentation
- [ ] Backbone unfreezing strategy (gradual unfreezing)
- [ ] Knowledge distillation loss
- [ ] Phase 2 training script (train_phase2.py)

---

## Phase 3: Text Generator Training
- [ ] Text description generator module
- [ ] Embedding alignment loss
- [ ] Phase 3 training script (train_phase3.py)

---

## Inference
- [ ] Inference pipeline
- [ ] Wardrobe index export (wardrobe_index.json)

---

## Color v2 — ColorNet (2026-12)

### Phân tích
- [x] Đo baseline nhánh màu Phase 2 (val SSENSE + 47 ảnh thực tế có nhãn tay)
- [x] Tìm nguyên nhân: nhãn màu nhiễu (58,5% mẫu chứa màu chi tiết), hue jitter, nền ảnh thực tế, pooled embedding
- [x] Phát hiện FP16 chậm ~5× trên GTX 1660 SUPER → train/suy luận FP32, `Phase2Config.use_amp=False`

### Dữ liệu
- [x] Bộ tách màu chính từ mô tả (`magic_eye/color_labels.py`), bảng 24 màu (tách `cream` khỏi `white`)
- [x] Index train/val/test cùng split Phase 2 (`color_work/build_color_index.py` → `color_work/color_index.json`)
- [x] Bộ ảnh thực tế có nhãn tay (`color_eval/realworld_gt.json`) + bản tách nền (`color_eval/nobg/`)
- [x] Augmentation an toàn cho màu + thay nền (`magic_eye/color_data.py`)

### Mô hình & huấn luyện
- [x] ColorNet: SigLIP + thống kê Lab theo patch + attention pooling, 2 nhánh dominant / presence (`magic_eye/color_model.py`)
- [x] `train_color.py` (FP32, layer-wise LR decay, đánh giá định kỳ)
- [x] Huấn luyện v1 (8.400 bước ≈ 1,75 epoch) → `checkpoints/color_v1/best.pt`
- [x] Fine-tune v2 với mô phỏng điều kiện chụp thực tế (`--capture-sim-prob 0.5`, 3.000 bước) → `checkpoints/color/best.pt`
- [x] Tối ưu ngưỡng màu phụ trên val + đánh giá test & ảnh thực tế (`evaluate_color.py`) — test 87,4% (baseline 71,4%), ảnh thực tế 95,7% (baseline 83,0%)

### Tích hợp
- [x] `magic_eye/color_predictor.py` (tách nền rembg tự động, TTA lật ngang, ngưỡng từng màu)
- [x] `inference.py` dùng ColorNet mặc định, đưa màu mới vào Phase 3; `--legacy-color`, `--color-bg`
- [x] Chạy lại inference trên `wardrobe_sample` (44/46 đúng màu đầu, bản cũ 38/46) + ảnh áo gấu (beige 90%, bản cũ blue 94%)
- [x] `--color-bg auto` = nền trơn → ảnh gốc, ngược lại → ensemble ảnh gốc + tách nền
- [x] Cập nhật README §10, LOG.md; dọn checkpoint trung gian

### Miền ảnh thực tế: nền trắng phẳng (2026-12-07)
- [x] Đo đặc điểm ảnh production (ảnh áo gấu: nền phẳng (241,241,240), không phải 255)
- [x] Benchmark nền trắng (`color_work/white_bg_bench.py`): SSENSE với nền 255 / 241 / 232 + ảnh thật tách nền đặt lên nền 241
- [x] Chuẩn hóa nền phẳng → 255 khi suy luận (`whiten_flat_background`, `ColorPredictor(whiten_bg=True)`)
- [x] Thử TTA nhiều view và ghép mô hình (`color_work/dump_probs.py`, `color_work/analyze_tta.py`)
- [x] Fine-tune v3 cho nền trắng (`--bg-style studio`, ánh sáng ấm + lạnh, 75% chỉ chỉnh món đồ) → test 88,2% (v2 87,4%), ảnh thật nền trắng 45/47
- [x] ~~TTA 5 view mặc định~~ → kiểm chứng trên ảnh production thật: TTA lật tốt hơn (203 so với 199/208) → `tta="flip"` mặc định, ngưỡng màu phụ tối ưu lại
- [x] Chạy lại inference trên `wardrobe_sample` (45/46) + ảnh áo gấu (beige 95%)
- [x] Nhãn tay 208 ảnh production thật (`color_eval/stylist_wardrobe_gt.json`), công cụ `color_work/predict_folder.py`, `color_work/eval_folder_gt.py`
- [x] Bản phát hành trên ảnh production: 203/208 = 97,6% (nhánh màu Phase 2 cũ: 182/208 = 87,5%)
- [x] Nhãn tay thư mục production thứ 2 (`color_eval/stylist_wardrobe2_gt.json`, 210 ảnh): 204/210 (cũ 194/210); tổng 418 ảnh: 407 = 97,4% (cũ 376 = 90,0%)
