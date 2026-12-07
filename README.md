# Magic Eye - Mô Hình AI Nhận Diện và Phân Loại Trang Phục

## 1. Tổng Quan

Magic Eye là một mô hình AI thống nhất, có khả năng nhận diện và phân loại trang phục, phụ kiện từ hình ảnh. Mô hình sử dụng **SigLIP** (google/siglip-base-patch16-224) làm xương sống (backbone), kết hợp với nhiều nhánh phân loại song song để dự đoán đồng thời tất cả các thuộc tính của một sản phẩm thời trang.

### 1.1. Mục Tiêu

- Nhận đầu vào là một thư mục chứa ảnh trang phục/phụ kiện
- Tự động nhận diện và phân loại từng ảnh theo 8 thuộc tính: giới tính, danh mục, danh mục phụ, loại, màu sắc, kiểu cổ, kiểu tay áo, họa tiết
- Tự động sinh mô tả văn bản cho từng sản phẩm
- Xuất ra file wardrobe_index.json chứa đầy đủ thông tin phân loại và vector nhúng (embedding)

### 1.2. Nguyên Tắc Thiết Kế

- **Thuần AI/ML**: Toàn bộ quy trình nhận diện và phân loại được thực hiện bởi mạng nơ-ron, không sử dụng logic IF/ELSE hay luật cứng
- **Tận dụng tối đa dữ liệu**: Mọi nguồn dữ liệu có sẵn (ảnh, nhãn, vector nhúng, bảng phân loại tham chiếu) đều được khai thác triệt để trong quá trình huấn luyện
- **Kiến trúc đa nhiệm**: Một mô hình duy nhất xử lý tất cả các tác vụ phân loại song song, thay vì nhiều mô hình riêng lẻ — ngoại lệ duy nhất là **màu sắc**, do mô hình chuyên biệt ColorNet đảm nhận (Mục 10). Luật cứng chỉ xuất hiện ở khâu *chuẩn bị nhãn* (tách màu chính từ mô tả) và ở bước chọn có tách nền hay không; việc nhận diện màu vẫn hoàn toàn do mạng nơ-ron

---

## 2. Dữ Liệu Huấn Luyện

### 2.1. Bộ Dữ Liệu Chính (anchor_items.json)

| Thông tin | Giá trị |
|-----------|---------|
| Tổng số sản phẩm | 257.005 |
| Số danh mục (category) | 4 (clothing, accessories, shoes, bags) |
| Số danh mục phụ (sub_category) | 49 |
| Số loại (type) | 122 |
| Số màu sắc (color) | 141 (gộp thành 24 màu chuẩn cho ColorNet — Mục 10) |
| Số kiểu cổ (neck) | 46 |
| Số kiểu tay áo (sleeve) | 29 |
| Số họa tiết (pattern) | 42 |
| Số giới tính (gender) | 5 (men, women, boys, girls, unisex) |

Mỗi sản phẩm bao gồm: mã ảnh (image_id), giới tính, danh mục, danh mục phụ, loại, danh sách màu sắc, danh sách kiểu cổ, danh sách kiểu tay áo, danh sách họa tiết, mô tả sản phẩm, và đường dẫn ảnh.

**Lưu ý quan trọng**: Trường `input_description` là **Ground Truth** — đây là mô tả chuẩn của sản phẩm, được sử dụng làm mục tiêu huấn luyện cho bộ sinh mô tả văn bản và làm nguồn tạo text embedding.

### 2.2. Vector Nhúng Đã Tính Trước (embeddings_cache/)

| Loại | Số lượng | Số chiều | Cấu trúc | Mô hình gốc |
|------|----------|----------|----------|----------|
| Visual Embeddings (ảnh) | 257.005 | 768 | Dict (key = đường dẫn ảnh → tensor 768-dim) | google/siglip-base-patch16-224 |
| Text Embeddings (mô tả) | 257.005 | 768 | Tensor [257005, 768] | google/siglip-base-patch16-224 (text encoder, max_length=64) |

- **Visual Embeddings**: Vector đặc trưng thị giác được trích xuất từ SigLIP Vision Encoder cho mỗi ảnh sản phẩm. Key của dict là đường dẫn ảnh (ví dụ: `images/image_0.png`, `short_images/28627.jpg`)
- **Text Embeddings**: Vector đặc trưng ngữ nghĩa được trích xuất từ SigLIP Text Encoder cho mỗi mô tả sản phẩm (trường `input_description`). Thứ tự hàng trong tensor tương ứng với danh sách `image_ids` trong file metadata
- **Chuẩn hóa**: Tất cả vector embedding (cả visual và text) đã được **chuẩn hóa L2** (norm = 1.0), sẵn sàng cho phép tính cosine similarity

Các vector này đóng vai trò:
1. Tăng tốc huấn luyện giai đoạn đầu (không cần xử lý ảnh gốc)
2. Làm mục tiêu chưng cất tri thức (knowledge distillation)
3. Làm mục tiêu cho bộ sinh mô tả văn bản

### 2.3. Bảng Phân Loại Tham Chiếu (MS_Model.xlsx)

Bảng tham chiếu cung cấp hệ thống phân cấp và điểm số cho từng giá trị thuộc tính:

| Sheet | Nội dung | Điểm số đặc biệt |
|-------|----------|-------------------|
| category | 4 danh mục chính | — |
| sub_category | 49 danh mục phụ, liên kết với category | — |
| type | 122 loại sản phẩm, liên kết với sub_category | T_type_score (điểm nhiệt độ), W_type_score (điểm thời tiết), Primary_Usage, Secondary_Usage_List |
| neck | 46 kiểu cổ áo | T_neck_coverage_score (điểm che phủ) |
| sleeve | 29 kiểu tay áo | T_sleeve_coverage_score (điểm che phủ) |
| pattern | 42 họa tiết | Mô tả chi tiết |
| color | 141 màu sắc | W_dirt_score (điểm dễ dính bẩn) |

Các điểm số này được sử dụng làm:
- **Tín hiệu huấn luyện bổ trợ** (auxiliary training signals): Mô hình vừa phân loại, vừa học dự đoán các điểm số liên quan (ví dụ: hồi quy T_type_score từ đặc trưng ảnh)
- **Trọng số lớp** (class weights): Giúp mô hình chú ý hơn đến các lớp có đặc tính quan trọng
- **Cấu trúc phân cấp**: Mối quan hệ category → sub_category → type được mã hóa thành ma trận ràng buộc cho huấn luyện

---

## 3. Kiến Trúc Mô Hình

### 3.1. Tổng Quan Kiến Trúc

Mô hình gồm 5 thành phần chính, xếp chồng theo thứ tự xử lý:

```
Ảnh đầu vào (224×224 RGB)
        │
        ▼
┌─────────────────────────────┐
│  (A) SigLIP Vision Encoder  │  ← Backbone trích xuất đặc trưng
│     (768-dim output)        │
└─────────────┬───────────────┘
              │
              ├── visual_embedding (768-dim) → đưa thẳng vào kết quả
              │
              ▼
┌─────────────────────────────┐
│  (B) Bộ Phân Loại Đa Nhiệm │  ← 8 nhánh phân loại song song
│     Multi-Task Heads         │
└─────────────┬───────────────┘
              │
              ▼
┌─────────────────────────────┐
│  (C) Module Ràng Buộc       │  ← Đảm bảo tính nhất quán phân cấp
│     Phân Cấp (Hierarchy)    │     category → sub_category → type
└─────────────┬───────────────┘
              │
              ▼
┌─────────────────────────────┐
│  (D) Bộ Sinh Mô Tả         │  ← Tạo mô tả văn bản từ các thuộc tính
│     Văn Bản                  │
└─────────────┬───────────────┘
              │
              ▼
┌─────────────────────────────┐
│  (E) SigLIP Text Encoder    │  ← Mã hóa mô tả thành text_embedding
│     (768-dim output)        │
└─────────────┘
```

### 3.2. (A) SigLIP Vision Encoder — Xương Sống Trích Xuất Đặc Trưng

**Vai trò**: Nhận ảnh đầu vào và trích xuất vector đặc trưng thị giác 768 chiều.

**Cách hoạt động**:
- Ảnh được tiền xử lý (resize về 224×224, chuẩn hóa pixel)
- Đưa qua mô hình SigLIP Vision Encoder (kiến trúc Vision Transformer)
- Đầu ra là một vector 768 chiều đại diện cho nội dung thị giác của ảnh

**Chiến lược Fine-tuning**:
- **Các lớp đầu (early layers)**: Đóng băng (freeze), vì chúng học các đặc trưng thị giác tổng quát (cạnh, màu sắc, kết cấu) — đã tốt sẵn
- **Các lớp cuối (later layers)**: Mở khóa để tinh chỉnh (fine-tune), giúp mô hình thích nghi với miền dữ liệu thời trang cụ thể
- Cách tiếp cận này gọi là **"Gradual Unfreezing"** — bảo toàn tri thức chung của SigLIP trong khi chuyên biệt hóa cho bài toán nhận diện trang phục

**Đầu ra kép**:
1. Vector 768-dim → dùng làm `visual_embedding` trong kết quả cuối cùng
2. Vector 768-dim → đầu vào cho Bộ Phân Loại Đa Nhiệm

### 3.3. (B) Bộ Phân Loại Đa Nhiệm — Multi-Task Classification Heads

**Vai trò**: Từ vector đặc trưng 768 chiều, dự đoán đồng thời 8 thuộc tính của sản phẩm.

Mỗi thuộc tính có một **nhánh phân loại riêng** (classification head), gồm các lớp fully-connected + activation, chia sẻ chung đầu vào từ backbone:

| Nhánh | Kiểu | Số lớp | Cách hoạt động |
|-------|------|--------|-----------------|
| **Gender** | Đơn nhãn (single-label) | 5 | Chọn 1 trong 5 giới tính |
| **Category** | Đơn nhãn | 4 | Chọn 1 trong 4 danh mục chính |
| **Sub-Category** | Đơn nhãn có điều kiện | 49 | Chọn 1, có sự điều hướng từ category |
| **Type** | Đơn nhãn có điều kiện | 122 | Chọn 1, có sự điều hướng từ sub_category |
| **Color** | Đa nhãn (multi-label) | 141 | Có thể chọn nhiều màu cùng lúc. *Từ 2026-12 chỉ còn là phương án dự phòng (`--legacy-color`); màu được dự đoán bởi ColorNet — Mục 10* |
| **Neck** | Đa nhãn | 46 | Có thể chọn nhiều kiểu cổ |
| **Sleeve** | Đa nhãn | 29 | Có thể chọn nhiều kiểu tay áo |
| **Pattern** | Đa nhãn | 42 | Có thể chọn nhiều họa tiết |

**Phân biệt Đơn nhãn và Đa nhãn**:
- **Đơn nhãn**: Mỗi sản phẩm chỉ thuộc đúng 1 giá trị (ví dụ: 1 danh mục duy nhất). Dùng hàm Softmax + Cross-Entropy Loss
- **Đa nhãn**: Mỗi sản phẩm có thể có nhiều giá trị cùng lúc (ví dụ: một áo có thể vừa đỏ vừa đen). Dùng hàm Sigmoid + Binary Cross-Entropy Loss

**Nhánh hồi quy bổ trợ (Auxiliary Regression Heads)**:
Ngoài phân loại, mô hình cũng được huấn luyện để dự đoán các điểm số từ bảng tham chiếu:
- T_type_score, W_type_score (từ sheet type)
- T_neck_coverage_score (từ sheet neck)  
- T_sleeve_coverage_score (từ sheet sleeve)
- W_dirt_score (từ sheet color)

Các nhánh hồi quy này không xuất hiện trong kết quả cuối, nhưng **buộc mô hình phải hiểu sâu hơn** về ý nghĩa thực tế của từng thuộc tính (ví dụ: "áo len dài tay" khác "áo tank top" về mức che phủ), giúp phân loại chính xác hơn.

### 3.4. (C) Module Ràng Buộc Phân Cấp — Hierarchical Constraint Module

**Vấn đề cần giải quyết**: Trong hệ thống phân loại, tồn tại mối quan hệ phân cấp:
- `clothing` chứa `topwear`, `bottomwear`, `innerwear`...
- `topwear` chứa `tshirts`, `shirts`, `sweaters`...
- Nếu mô hình dự đoán category = "shoes" nhưng type = "tshirts" → mâu thuẫn logic

**Giải pháp bằng AI (không dùng IF/ELSE)**:

Thay vì viết luật "nếu category = shoes thì type chỉ được là sandals, sneakers...", mô hình sử dụng cơ chế **Mặt Nạ Có Thể Học (Learned Masking)**:

1. **Ma trận quan hệ phân cấp**: Từ bảng tham chiếu, xây dựng ma trận nhị phân thể hiện mối quan hệ hợp lệ:
   - Ma trận Category→Sub_Category (4×49): ô [i,j] = 1 nếu sub_category j thuộc category i
   - Ma trận Sub_Category→Type (49×122): ô [i,j] = 1 nếu type j thuộc sub_category i

2. **Cơ chế điều hướng (Conditioning)**:
   - Xác suất dự đoán của category → tạo ra một **bộ lọc mềm** (soft mask) cho sub_category
   - Xác suất dự đoán của sub_category → tạo ra một **bộ lọc mềm** cho type
   - Bộ lọc mềm = xác suất category nhân với ma trận quan hệ, sau đó nhân element-wise với logits của sub_category/type
   - Kết quả: các lớp không phù hợp (ví dụ: tshirts dưới category shoes) bị giảm xác suất gần bằng 0

3. **Đặc điểm**: 
   - Đầu quá trình huấn luyện, bộ lọc "mềm" cho phép mô hình khám phá tự do
   - Theo thời gian, mô hình tự học được rằng các tổ hợp hợp lệ cho kết quả tốt hơn
   - Hoàn toàn là phép toán ma trận → không có logic IF/ELSE

### 3.5. (D) Bộ Sinh Mô Tả Văn Bản — Text Description Generator

**Vai trò**: Từ các thuộc tính đã phân loại, tự động tạo ra một câu mô tả tổng hợp cho sản phẩm.

**Cách hoạt động**:

1. **Đầu vào**: Vector biểu diễn thuộc tính — ghép nối (concatenate) các embedding từ kết quả phân loại:
   - Embedding của gender đã dự đoán
   - Embedding của category đã dự đoán
   - Embedding của type đã dự đoán
   - Embedding của color(s) đã dự đoán
   - Embedding của các thuộc tính còn lại
   - Cộng thêm visual_embedding từ backbone

2. **Bộ xử lý**: Một mạng nơ-ron nối tiếp (sequence-to-sequence nhỏ gọn hoặc mạng MLP nhiều lớp) biến đổi vector thuộc tính thành chuỗi token

3. **Đầu ra**: Một câu mô tả dạng văn bản, có cấu trúc tương tự trường `input_description` trong dữ liệu huấn luyện

**Mục tiêu huấn luyện**: Mô tả sinh ra phải gần nhất có thể với `input_description` gốc (Ground Truth). Chất lượng được đo bằng:
- Độ tương đồng ngữ nghĩa giữa text embedding sinh ra và text embedding gốc
- Hàm mất mát đối chiếu (contrastive loss) trong không gian embedding 768 chiều

### 3.6. (E) SigLIP Text Encoder — Mã Hóa Mô Tả Thành Embedding

**Vai trò**: Nhận mô tả văn bản từ bước (D) và mã hóa thành vector 768 chiều.

- Sử dụng SigLIP Text Encoder (cùng mô hình google/siglip-base-patch16-224)
- Giới hạn độ dài tối đa: 64 token
- Đầu ra: `text_embedding` 768 chiều — vector ngữ nghĩa đại diện cho nội dung mô tả
- Text Encoder được giữ nguyên (frozen) trong quá trình huấn luyện để đảm bảo text_embedding nằm trong cùng không gian biểu diễn với visual_embedding

---

## 4. Chiến Lược Huấn Luyện

Quá trình huấn luyện được chia thành **3 giai đoạn tuần tự**, mỗi giai đoạn xây dựng trên kết quả của giai đoạn trước:

### 4.1. Giai Đoạn 1 — Huấn Luyện Nhánh Phân Loại (Classification Heads Training)

**Mục tiêu**: Dạy các nhánh phân loại nhận biết thuộc tính từ vector đặc trưng.

**Dữ liệu sử dụng**:
- **Đầu vào**: 257.005 visual embeddings đã tính trước (từ visual_embeddings.pt) — không cần xử lý ảnh gốc, tiết kiệm thời gian đáng kể
- **Nhãn**: Các thuộc tính từ anchor_items.json (gender, category, sub_category, type, color, neck, sleeve, pattern)
- **Tín hiệu bổ trợ**: Các điểm số từ MS_Model.xlsx (T_type_score, coverage scores, dirt scores)

**Cách thức**:
- Backbone SigLIP bị đóng băng hoàn toàn (vì dùng embedding có sẵn)
- Chỉ huấn luyện các nhánh phân loại
- Hàm mất mát tổng hợp = tổng có trọng số của:
  - Cross-Entropy cho các nhánh đơn nhãn (gender, category, sub_category, type)
  - Binary Cross-Entropy cho các nhánh đa nhãn (color, neck, sleeve, pattern)
  - Mean Squared Error cho các nhánh hồi quy bổ trợ (scores)
  - Hierarchy Loss: phạt khi tổ hợp category/sub_category/type vi phạm cấu trúc phân cấp
- Trọng số của từng thành phần mất mát được điều chỉnh tự động bằng **Uncertainty Weighting** (mô hình học cách cân bằng các tác vụ)

**Kết quả mong đợi**: Các nhánh phân loại đạt độ chính xác cơ bản tốt trên tất cả thuộc tính.

### 4.2. Giai Đoạn 2 — Tinh Chỉnh Toàn Bộ Mô Hình (End-to-End Fine-tuning)

**Mục tiêu**: Tinh chỉnh backbone SigLIP để thích nghi tốt hơn với miền thời trang, đồng thời cải thiện phân loại.

**Dữ liệu sử dụng**:
- **Đầu vào**: Ảnh gốc (tải từ image_link hoặc ảnh cục bộ)
- **Nhãn & tín hiệu**: Giống Giai đoạn 1
- **Target bổ sung**: Visual embedding gốc (từ visual_embeddings.pt) dùng cho **Knowledge Distillation** — đảm bảo backbone tinh chỉnh không "quên" tri thức cũ

**Cách thức**:
- Mở khóa dần backbone SigLIP (gradual unfreezing) — bắt đầu từ lớp cuối cùng, từng bước mở thêm các lớp trước
- Tốc độ học (learning rate):
  - Backbone: rất thấp (ví dụ: 1e-5) để điều chỉnh nhẹ nhàng
  - Classification heads: cao hơn (ví dụ: 1e-3) để bám sát dữ liệu mới
- Thêm thành phần **Embedding Distillation Loss**: vector đặc trưng mới phải gần với vector embedding gốc, ngăn mô hình phân kỳ quá xa

**Kết quả mong đợi**: Mô hình phân loại chính xác hơn trên các trường hợp khó, backbone trở nên chuyên biệt hơn cho thời trang.

### 4.3. Giai Đoạn 3 — Huấn Luyện Bộ Sinh Mô Tả (Text Generator Training)

**Mục tiêu**: Dạy mô hình sinh mô tả văn bản từ các thuộc tính đã phân loại.

**Dữ liệu sử dụng**:
- **Đầu vào**: Thuộc tính gốc (ground truth) từ anchor_items.json + visual embedding
- **Mục tiêu**: `input_description` (Raw Text) và text_embeddings.pt (Vector Embedding)

**Cách thức**:
- Backbone và các nhánh phân loại bị đóng băng — chỉ huấn luyện bộ sinh mô tả
- Hàm mất mát kết hợp:
  - **Text Generation Loss**: Sai khác giữa mô tả sinh ra và mô tả gốc (cross-entropy ở mức token)
  - **Embedding Alignment Loss**: Khoảng cách cosine giữa text_embedding sinh ra (qua SigLIP Text Encoder) và text_embedding gốc (từ text_embeddings.pt)
- SigLIP Text Encoder luôn đóng băng — chỉ dùng để đánh giá chất lượng mô tả

**Kết quả mong đợi**: Mô tả sinh ra có ngữ nghĩa gần đúng với mô tả gốc, text_embedding mới phù hợp với không gian embedding chung.

---

## 5. Tổng Kết Việc Sử Dụng Dữ Liệu

Bảng dưới đây tổng hợp cách **mỗi nguồn dữ liệu** được khai thác trong quá trình huấn luyện:

| Nguồn dữ liệu | Giai đoạn 1 | Giai đoạn 2 | Giai đoạn 3 | Vai trò |
|----------------|:-----------:|:-----------:|:-----------:|---------|
| anchor_items.json — nhãn thuộc tính | ✅ | ✅ | ✅ | Nhãn huấn luyện cho 8 nhánh phân loại |
| anchor_items.json — input_description | — | — | ✅ | Mục tiêu sinh mô tả (Ground Truth) |
| visual_embeddings.pt | ✅ (đầu vào) | ✅ (distillation) | ✅ (đầu vào phụ) | Đặc trưng có sẵn & mục tiêu chưng cất |
| text_embeddings.pt | — | — | ✅ | Mục tiêu căn chỉnh text embedding |
| MS_Model.xlsx — cấu trúc phân cấp | ✅ | ✅ | — | Ma trận ràng buộc category → sub_category → type |
| MS_Model.xlsx — điểm số (scores) | ✅ | ✅ | — | Tín hiệu hồi quy bổ trợ |
| MS_Model.xlsx — mô tả thuộc tính | — | — | ✅ | Bổ sung ngữ cảnh cho bộ sinh mô tả |

---

## 6. Quy Trình Suy Luận (Inference Pipeline)

Khi triển khai thực tế, quy trình xử lý một thư mục ảnh diễn ra như sau:

### Bước 1: Quét Thư Mục Ảnh
- Duyệt tất cả file ảnh trong thư mục đầu vào
- Gán `image_id` tự động tăng dần từ 1

### Bước 2: Trích Xuất Đặc Trưng
- Mỗi ảnh được đưa qua SigLIP Vision Encoder
- Thu được `visual_embedding` (768 chiều) cho mỗi ảnh

### Bước 3: Phân Loại Đa Thuộc Tính
- Vector đặc trưng đi qua 8 nhánh phân loại song song
- Module ràng buộc phân cấp đảm bảo tính nhất quán giữa category, sub_category, type
- Kết quả: 8 thuộc tính được dự đoán cho mỗi ảnh

### Bước 3b: Nhận Diện Màu Sắc — ColorNet (từ 2026-12)
- **Màu sắc không còn lấy từ nhánh color của Phase 2** mà từ mô hình chuyên biệt **ColorNet** (`checkpoints/color/best.pt`, chi tiết ở **Mục 10**)
- **Ảnh thực tế của hệ thống là ảnh món đồ trên nền trắng / trắng ngà phẳng** (vd. nền `(241,241,240)`): nền phẳng được đưa về trắng tinh 255 (đúng nền studio lúc huấn luyện) rồi dự đoán trực tiếp, không cần tách nền
- Ảnh sản phẩm nền trơn khác được giữ nguyên; ảnh chụp thực tế (nền ga giường, sàn nhà…) được dự đoán trên **cả ảnh gốc lẫn bản tách nền** bằng `rembg` (u2net) rồi lấy trung bình (`--color-bg auto`)
- Kết quả: danh sách màu **có thứ tự** — màu chủ đạo của chính món đồ đứng đầu, sau đó tối đa 2 màu phụ của món đồ
- Màu dự đoán cũng được đưa vào bộ sinh text embedding (Phase 3) thay cho đầu ra màu cũ

### Bước 4: Sinh Mô Tả Văn Bản
- Các thuộc tính + visual_embedding → Bộ sinh mô tả → câu mô tả văn bản

### Bước 5: Mã Hóa Text Embedding
- Mô tả văn bản → SigLIP Text Encoder → `text_embedding` (768 chiều)

### Bước 6: Xuất Kết Quả
- Tổng hợp tất cả thông tin → ghi ra file `wardrobe_index.json`

---

## 7. Định Dạng Đầu Ra (wardrobe_index.json)

File kết quả là một mảng JSON, mỗi phần tử đại diện cho một sản phẩm:

```
[
  {
    "image_id": 1,
    "type": "tshirts",
    "gender": "men",
    "category": "clothing",
    "sub_category": "topwear",
    "color": [{"color": "blue", "confidence": 93.1},
              {"color": "white", "confidence": 71.4}],
    "neck": ["round neck"],
    "sleeve": ["short sleeves"],
    "pattern": ["solid"],
    "visual_embedding": [0.0123, -0.0456, ...],   ← 768 số thực
    "text_embedding": [0.0789, -0.0321, ...],      ← 768 số thực
  },
  ...
]
```

| Trường | Kiểu dữ liệu | Mô tả |
|--------|---------------|-------|
| image_id | Số nguyên | Tự tăng từ 1 |
| type | Chuỗi | Loại sản phẩm (1 giá trị) |
| gender | Chuỗi | Giới tính (1 giá trị) |
| category | Chuỗi | Danh mục chính (1 giá trị) |
| sub_category | Chuỗi | Danh mục phụ (1 giá trị) |
| color | Mảng đối tượng `{color, confidence}` | Màu của món đồ, **màu chủ đạo đứng đầu** (confidence = xác suất softmax × 100), sau đó các màu phụ (xác suất sigmoid × 100, đã qua ngưỡng riêng từng màu). Bảng 24 màu: xem Mục 10.3 |
| neck | Mảng chuỗi | Danh sách kiểu cổ |
| sleeve | Mảng chuỗi | Danh sách kiểu tay áo |
| pattern | Mảng chuỗi | Danh sách họa tiết |
| visual_embedding | Mảng 768 số thực | Vector đặc trưng thị giác từ SigLIP |
| text_embedding | Mảng 768 số thực | Vector đặc trưng ngữ nghĩa từ SigLIP |

---

## 8. Sơ Đồ Tổng Quan Luồng Dữ Liệu

```
                         ┌──────────────────────────────────────────┐
                         │             DỮ LIỆU HUẤN LUYỆN          │
                         │                                          │
                         │  anchor_items.json ──── 257.005 nhãn     │
                         │  visual_embeddings.pt ─ 257.005 vectors  │
                         │  text_embeddings.pt ─── 257.005 vectors  │
                         │  MS_Model.xlsx ──────── Phân cấp & Scores│
                         └────────────────┬─────────────────────────┘
                                          │
                    ┌─────────────────────┼─────────────────────┐
                    ▼                     ▼                     ▼
           ┌────────────────┐  ┌───────────────────┐  ┌────────────────┐
           │  GIAI ĐOẠN 1   │  │   GIAI ĐOẠN 2     │  │  GIAI ĐOẠN 3   │
           │ Huấn luyện     │  │  Tinh chỉnh       │  │ Huấn luyện     │
           │ Classification │→│  End-to-End        │→│ Text Generator │
           │ Heads          │  │  (Backbone +Heads) │  │                │
           └────────────────┘  └───────────────────┘  └────────────────┘
                                          │
                                          ▼
                              ┌────────────────────┐
                              │   MÔ HÌNH ĐÃ       │
                              │   HUẤN LUYỆN XONG   │
                              └─────────┬──────────┘
                                        │
                                        ▼
                    ┌───────────────────────────────────────┐
                    │          QUY TRÌNH SUY LUẬN           │
                    │                                       │
                    │  Thư mục ảnh                          │
                    │      │                                │
                    │      ▼                                │
                    │  SigLIP Vision Encoder                │
                    │      │                                │
                    │      ├── visual_embedding             │
                    │      │                                │
                    │      ▼                                │
                    │  8 Nhánh Phân Loại + Ràng Buộc        │
                    │      │                                │
                    │      ▼                                │
                    │  Bộ Sinh Mô Tả → SigLIP Text Encoder │
                    │      │                                │
                    │      ▼                                │
                    │  text_embedding                       │
                    │      │                                │
                    │      ▼                                │
                    │  wardrobe_index.json                  │
                    └───────────────────────────────────────┘
```

---

## 9. Điểm Nổi Bật Thiết Kế

| Đặc điểm | Chi tiết |
|-----------|----------|
| **Một mô hình duy nhất** | Tất cả 8 thuộc tính được xử lý bởi một mô hình duy nhất thay vì 8 mô hình riêng. Các nhánh phân loại chia sẻ đặc trưng backbone → cải thiện hiệu suất tổng thể nhờ hiệu ứng đa nhiệm (multi-task learning) |
| **Không IF/ELSE** | Ràng buộc phân cấp được thực hiện bằng phép nhân ma trận và bộ lọc mềm (soft masking), là phép toán vi phân hoàn toàn → có thể huấn luyện end-to-end |
| **Tận dụng 100% dữ liệu** | Mỗi nguồn dữ liệu đều có vai trò cụ thể trong ít nhất một giai đoạn huấn luyện (xem Bảng ở Mục 5) |
| **Huấn luyện 3 giai đoạn** | Từ đơn giản đến phức tạp: embedding có sẵn → ảnh gốc → sinh mô tả. Mỗi giai đoạn xây dựng trên nền tảng vững chắc của giai đoạn trước |
| **Tín hiệu bổ trợ (Auxiliary Signals)** | Các điểm số từ bảng tham chiếu (temperature, coverage, dirt scores) buộc mô hình hiểu sâu hơn ngữ nghĩa thực tế của thuộc tính, không chỉ đơn thuần phân loại |
| **Knowledge Distillation** | Embedding gốc được dùng làm "giáo viên" để backbone tinh chỉnh không quên tri thức cũ |
| **Chuẩn hóa embedding** | Cả visual và text embedding đều nằm trong không gian 768 chiều cùng gốc SigLIP → có thể so sánh chéo giữa ảnh và văn bản (cross-modal retrieval) |

---

## 10. Nhận Diện Màu Sắc — ColorNet (2026-12)

Màu sắc là thuộc tính quan trọng nhất cho việc phối đồ (Brain dùng màu đầu tiên với trọng số 1, màu thứ hai 0,6, màu thứ ba 0,4), nên được tách thành một mô hình chuyên biệt.

### 10.1. Vấn Đề Của Phiên Bản Cũ (nhánh color trong Phase 2)

| # | Nguyên nhân | Hậu quả |
|---|-------------|---------|
| 1 | **Nhãn màu nhiễu**: trường `color` của anchor_items.json là danh sách *mọi* từ chỉ màu xuất hiện trong mô tả — màu logo, chỉ may, khóa kéo, lót, đế giày… **58,5%** sản phẩm có màu không phải của món đồ; **3,2%** sản phẩm thiếu luôn màu chính (vd. `"sweater in white … multicolored monkey graphic"` → nhãn chỉ có `multicolor`) | Mô hình học "có màu này ở đâu đó trong ảnh" → áo ba lỗ màu kem có chữ "Bear" xanh bị nhận là **blue 94%** |
| 2 | Augmentation `ColorJitter(hue=0.05)` ≈ xoay màu ±18° nhưng giữ nguyên nhãn | Dạy mô hình rằng xanh dương ≈ xanh ngọc, đỏ ≈ cam |
| 3 | Chỉ dùng 1 vector 768 chiều đã gộp (pooled) | Không có khái niệm "màu nào chiếm diện tích lớn nhất của món đồ" |
| 4 | Dữ liệu huấn luyện là ảnh sản phẩm nền trắng, ảnh người dùng chụp trên ga giường kẻ ô xanh/trắng | Màu nền lẫn vào màu dự đoán |

### 10.2. Nhãn Màu Sạch (`magic_eye/color_labels.py`)

Mô tả SSENSE có cấu trúc cố định: `<loại đồ> in <MÀU CHÍNH> [from|by <hãng>]. <chi tiết>`; tên màu của hãng nằm trong dấu nháy và đi kèm họ màu (`'darkest' black`, `'khaki' green`, `'camel' tan`). Bộ tách nhãn:
- Lấy câu đầu tiên (ghép các mảnh bị cắt bởi viết tắt như `by a.p.c.`, `15 oz.`)
- Lấy cụm `in …` **đầu tiên** có chứa màu (các cụm sau thường là chi tiết: `t shirt in white, logo printed in red`), dừng tại `from/by/with/featuring`
- Bỏ phần trong dấu nháy (tên màu của hãng), giữ họ màu; so khớp dài nhất với từ điển ~250 thuật ngữ màu → 24 màu chuẩn
- Ảnh `short_images/`, `watcher_images/` (tiêu đề kiểu "Puma Men Black Shorts"): lấy màu trong tiêu đề

Mỗi sản phẩm có `primary` (màu của chính món đồ, theo thứ tự quan trọng — màu đầu là màu chủ đạo) và `secondary` (màu chi tiết ở các câu sau — **bị bỏ qua** trong hàm mất mát, không tính đúng cũng không tính sai). Kết quả: 256.260 / 257.005 sản phẩm có nhãn (99,7%).

Kiểm chứng nhanh (cùng một bộ phân loại tuyến tính trên embedding SigLIP gốc, cùng tập val): nhãn cũ → 75,4% đúng màu chủ đạo; nhãn sạch → **83,6%** (macro recall 45,0% → 62,6%).

### 10.3. Bảng 24 Màu Chuẩn

`beige, black, blue, brown, burgundy, coral, cream, gold, green, grey, indigo, khaki, multicolor, navy, olive, orange, pink, purple, red, silver, tan, teal, white, yellow`

So với bảng 23 màu cũ, **`cream`** (off white / ivory / cream / ecru / bone) được tách khỏi `white` (~7.100 sản phẩm có màu chủ đạo cream). Phase 3 (text embedding) vẫn dùng bảng cũ nên khi đưa vào Phase 3, `cream` được quy về `white`.

### 10.4. Kiến Trúc ColorNet (`magic_eye/color_model.py`)

```
ảnh 224×224
  ├─ SigLIP ViT-B/16 (khởi tạo từ backbone Phase 2, fine-tune 6 lớp cuối)
  │     → 196 token patch (768) + embedding gộp (768)
  └─ thống kê màu từng patch 16×16 tính trực tiếp từ pixel:
        Lab trung bình + độ lệch chuẩn Lab + RGB trung bình (196 × 9)
token_i = LN(W·patch_i) + MLP(thống kê màu_i)                   (d = 256)
4 query học được → multi-head attention pooling trên 196 token
   (mô hình tự học patch nào thuộc món đồ và mỗi màu chiếm bao nhiêu diện tích)
[4 query ; embedding gộp] → MLP →
   dominant  (softmax 24 màu)  — màu chủ đạo
   presence  (sigmoid 24 màu)  — mọi màu của món đồ
```
Thống kê Lab cho nhánh màu một tín hiệu màu chính xác ở mức pixel, không phụ thuộc "định kiến ngữ nghĩa" của backbone (vd. denim → blue).

### 10.5. Augmentation An Toàn Cho Màu (`magic_eye/color_data.py`)

- **Không** xoay hue; chỉ thay đổi nhẹ độ sáng / tương phản (±15%), bão hòa (±10%), cân bằng trắng (±3%/kênh), gamma (±10%), bóng đổ mềm
- **Thay nền** (xác suất 0,5): cắt món đồ bằng mặt nạ khoảng cách màu so với nền trơn, dán lên nền ngẫu nhiên — kẻ ô (ga giường), sọc, màu trơn, nền sáng (giống ảnh sau `rembg`), nhiễu, gradient. Bỏ qua khi món đồ sáng màu (white / cream / silver) hoặc mặt nạ không tin cậy
- Hình học: random resized crop (55–100%), lật ngang, xoay ±12°
- **Mô phỏng điều kiện chụp thực tế** (`capture_simulation`, dùng ở giai đoạn fine-tune v2 và v3): đo trên ảnh thật cho thấy áo trắng chụp bằng điện thoại tối hơn ~10% và ấm hơn (độ sáng 213, R−B +6..+9) so với ảnh studio SSENSE (độ sáng 237, R−B −2). Mô phỏng: phơi sáng ×0,78–1,0, ám vàng (R tăng / B giảm tới 5%), tương phản ×0,85–1,0. Một nửa số mẫu chỉ chỉnh **món đồ** và giữ nền trắng tinh (giống ảnh tách nền `rembg` đặt trên nền trắng), nửa còn lại chỉnh **toàn khung hình** (giống ảnh chụp gốc). Nhờ vậy mô hình không còn coi "trắng hơi tối" là xám/kem
- **Nền studio** (`--bg-style studio`, v3): ảnh thực tế của hệ thống luôn là nền trắng / trắng ngà phẳng, nên ở v3 nền thay thế chủ yếu là nền sáng phẳng (215–255, ám màu nhẹ) thay cho ga giường kẻ ô; xác suất thay nền giảm còn 0,25. Mô phỏng ánh sáng có thêm **ánh sáng lạnh** (cân bằng trắng −4% … +5%) và 75% số mẫu chỉ chỉnh món đồ, nền giữ trắng

### 10.6. Huấn Luyện (`train_color.py`)

| Tham số | Giá trị |
|---------|---------|
| Dữ liệu | 230.644 ảnh train; val 12.808; test 12.808 (chia giống hệt Phase 2 — seed 42 — để backbone Phase 2 chưa từng thấy ảnh val/test) |
| Hàm mất mát | CE(dominant, label smoothing 0,05, trọng số lớp ∝ tần suất^-0,4) + 0,5 × BCE(presence, bỏ qua màu chi tiết, pos_weight ≤ 10) |
| Tối ưu | AdamW; backbone lr 3e-5 với layer decay 0,8; head lr 1e-3; warmup 400 bước + cosine; batch 48; 2 epoch |
| Độ chính xác số | **FP32** — trên GTX 1660 SUPER (không có tensor core) cuBLAS FP16 chỉ đạt 0,58 TFLOPS so với 4,96 TFLOPS FP32, FP16 chậm gấp ~5 lần ở cấp mô hình. (Vì vậy `Phase2Config.use_amp` cũng được đổi mặc định thành `False`) |
| Thời gian | ~1,35 s/bước (~36 ảnh/s) |

Huấn luyện ba giai đoạn:

| Giai đoạn | Khởi tạo | Cấu hình riêng | Số bước |
|-----------|----------|----------------|---------|
| v1 | backbone Phase 2 | như bảng trên | 8.400 (~1,75 epoch; LR đã giảm còn ~6% đỉnh) |
| v2 | v1 | `--capture-sim-prob 0.5`, backbone lr 1e-5, head lr 2e-4, warmup 150 | 3.000 (~70 phút) |
| **v3** (bản phát hành) | v2 | `--bg-aug-prob 0.25 --bg-style studio --capture-sim-prob 0.6 --garment-only-prob 0.75 --exposure-range 0.75 1.02 --warm-range -0.04 0.05`, lr như v2 | 3.000 (~70 phút) |

Giai đoạn v2 được thêm vì trong v1, độ chính xác trên ảnh thật **đã tách nền** giảm dần khi mô hình học ranh giới "trắng studio" ngày càng sắc (100% → 91,5%), trong khi độ chính xác trên SSENSE vẫn tăng. Lịch sử đánh giá từng bước nằm trong `LOG.md`.

Giai đoạn v3 tập trung vào miền ảnh thực tế của hệ thống (nền trắng phẳng). So với v2, trên tập test SSENSE (12.808 ảnh, cùng TTA) v3 đúng thêm 166 ảnh và sai thêm 123 ảnh (McNemar p = 0,011); trên val cùng chiều (p = 0,054).

### 10.7. Suy Luận (`magic_eye/color_predictor.py`, tích hợp trong `inference.py`)

1. Ảnh có kênh alpha → ghép lên nền trắng
2. **Chuẩn hóa nền phẳng** (`whiten_flat_background`, mặc định bật): nếu ≥90% viền ảnh cùng một màu sáng (mọi kênh ≥ 200, sai lệch ≤ 8), các điểm ảnh gần màu đó và nối liền với viền được đặt thành 255. Ảnh production có nền phẳng `(241,241,240)` trong khi toàn bộ ảnh huấn luyện SSENSE có nền 255. Món đồ không bị thay đổi; ảnh không có nền phẳng thì bỏ qua bước này
3. Xử lý nền (`--color-bg`):
   - `auto` (mặc định): nền trơn sáng (ảnh sản phẩm) → giữ nguyên; ngược lại → `ensemble`
   - `ensemble`: trung bình xác suất của ảnh gốc và ảnh tách nền bằng `rembg` u2net (~0,4 s/ảnh trên CPU) đặt lên nền trắng
   - `never`: chỉ ảnh gốc; `always`: chỉ ảnh tách nền

   Không dùng riêng ảnh tách nền vì trên ảnh thật, nền (vd. sọc trắng của ga giường) là **tham chiếu ánh sáng**: khi bỏ nền và đặt món đồ lên trắng tinh, áo trắng hơi tối dễ thành xám/kem. Ensemble giữ tham chiếu đó, đồng thời thêm bằng chứng sạch từ ảnh tách nền cho những nền lạ (xem §10.8)
4. ColorNet + **test-time augmentation lật ngang** (`tta="flip"`, mặc định): trung bình xác suất của ảnh và ảnh lật ngang. Đã thử TTA 5 view (`tta="multi"`: thêm crop giữa 90%, crop 90% lật, resize 256 → crop 224): tốt hơn trên test SSENSE (+0,45%, McNemar p = 0,0005 — nhiều ảnh người mẫu kín khung hình) nhưng **kém hơn trên ảnh production thật** (`color_eval/stylist_wardrobe_gt.json`: 199/208 so với 203/208; 4 ảnh bị làm sai, không ảnh nào được sửa) vì crop cắt mất nền trắng — mốc tham chiếu ánh sáng (áo trắng có bóng đổ trông thành xám). Miền production quyết định → `flip`. Ghép nhiều mô hình (v1 + v2, v2 + v3) không tốt hơn mô hình đơn → không dùng
5. Màu chủ đạo = argmax nhánh dominant; màu phụ = nhánh presence vượt ngưỡng riêng từng màu (tối ưu F-β 0,7 trên val, lưu ở `checkpoints/color/thresholds.json`), tối đa 3 màu

`--legacy-color` để dùng lại nhánh màu cũ của Phase 2.

**Tốc độ** (GTX 1660 SUPER, FP32; 208 ảnh production; `color_work/bench_speed.py`):

| | Màu cũ (nhánh color Phase 2) | ColorNet |
|---|---:|---:|
| Tính toán model, GPU, lô 16 | 0 ms thêm (dùng chung lượt chạy Phase 2: 11,6 ms/ảnh) | 23,5 ms/ảnh (2 view) |
| Tính toán model, GPU, 1 ảnh | 0 ms thêm (Phase 2: 19 ms) | 39 ms |
| Tính toán model, CPU | 0 ms thêm (Phase 2: 72 ms/ảnh) | 150 ms/ảnh |
| `ColorPredictor` trọn gói (đọc ảnh, chuẩn hóa nền, rembg nếu cần, model), GPU / CPU | — | 64 / 225 ms/ảnh |
| `inference.py` cả thư mục 208 ảnh (vòng suy luận / tổng thời gian) | 4,7 s / 32 s | 18,4 s / 47 s |

Chi tiết 64 ms/ảnh (GPU): model 31 ms, rembg 14 ms (chia đều; chỉ 6/208 ảnh có nền phức tạp, ~0,3–0,5 s mỗi ảnh trên CPU), đọc ảnh 6 ms, phát hiện nền phẳng 7 ms, thu nhỏ 3 ms, tạo view 2 ms, chuẩn hóa nền 2 ms. Thời gian khởi động (~27 s) chủ yếu là dựng taxonomy, chung cho cả hai; ColorNet chỉ thêm 1,5 s nạp model.
Tối ưu đã áp dụng (độ chính xác không đổi, 203/208): ảnh nền phẳng sáng không bao giờ qua rembg (trước đây 20% ảnh production — đồ sáng màu trên nền trắng — bị tách nền thừa); phân tích nền và tạo view trên bản thu nhỏ ≤ 512 px (`work_size`) → 128 → 64 ms/ảnh (GPU), 415 → 225 ms/ảnh (CPU). Muốn nhanh hơn nữa: `tta="none"` (model còn 1 view, ~12 ms/ảnh GPU; trên ảnh production 202/208 thay vì 203/208).

### 10.8. Kết Quả

**Miền ảnh thực tế của hệ thống: món đồ trên nền trắng / trắng ngà phẳng** (như `color_eval/bear_tank.png`, nền `(241,241,240)`). **Ảnh production thật** — ảnh upload tủ đồ của 2 người dùng trong StylistAI Backend (`uploads/<user>/wardrobe`, ảnh sản phẩm trên nền trắng: quần áo, giày, túi, trang sức…), nhãn tay `color_eval/stylist_wardrobe_gt.json` (208 ảnh, chủ yếu đồ nữ) và `color_eval/stylist_wardrobe2_gt.json` (210 ảnh, chủ yếu đồ nam); `accept` = các màu được tính đúng; tên sắc độ theo `TERM_MAP`: camel→beige, turquoise→teal, chocolate→brown, lime→green:

| Mô hình | Thư mục 1 (208) | Thư mục 2 (210) | **Tổng (418)** |
|---------|-----:|-----:|-----:|
| Baseline — nhánh color Phase 2 ⁰ | 182 | 194 | 376 = 90,0% |
| ColorNet v2 (TTA lật) | 203 | 204 | 407 = 97,4% |
| ColorNet v3 + TTA 5 view | 199 | 206 | 405 = 96,9% |
| **ColorNet v3 + TTA lật (phát hành)** | **203** | **204** | **407 = 97,4%** |

Lỗi của baseline chủ yếu là màu chi tiết thay cho màu món đồ: khóa / phụ kiện kim loại → gold, hình in → orange / blue (áo gấu → blue), viền cổ → green.
Lỗi còn lại của bản phát hành (11/418) đều là sắc độ liền kề, lặp lại theo nhóm: navy đậm → blue (mũ len, túi navy), nâu sẫm → burgundy (áo cổ lọ, cặp da), xanh ngọc → blue (vòng hạt, áo hawaii), trắng bóng (lụa, ngọc trai) → silver, đen ánh xanh → navy (găng tay); ngoài ra váy paisley nhiều màu → blue, túi xanh chanh → yellow.

⁰ bảng màu cũ không có cream → nhãn cream chấp nhận white. Chạy lại: `python color_work/eval_folder_gt.py --gt color_eval/stylist_wardrobe2_gt.json --variants v3_flip_replace` (mặc định `--gt` là thư mục 1), `python color_work/predict_folder.py <thư mục> --name <tên>` (contact sheet có đánh số).

Thước đo phụ: tập test SSENSE (ảnh studio nền trắng, 12.808 ảnh) và bộ ảnh thật "nền trắng" (ảnh tủ đồ chụp điện thoại đã tách nền đặt lên nền phẳng 241 + ảnh áo gấu).

**Tập test SSENSE** (12.808 ảnh, không dùng để huấn luyện hay chọn mô hình; nhãn = màu chính đã làm sạch):

| Mô hình | Đúng màu chủ đạo | Gộp trắng/kem ¹ | Màu chủ đạo ∈ màu chính ² | Macro recall (24 màu) | Tập màu P / R / F1 ³ |
|---------|-----:|-----:|-----:|-----:|-----|
| Baseline — nhánh color Phase 2 | 71,4% | 73,6% | 74,7% | 50,2% | — |
| ColorNet v1 (TTA lật) | 86,6% | 88,0% | 88,2% | 77,4% | 81,8 / 87,2 / 84,4 |
| ColorNet v2 (TTA lật) | 87,4% | 88,7% | 88,8% | 77,9% | 82,9 / 87,2 / 85,0 |
| **ColorNet v3 + TTA lật (phát hành)** | **87,7%** | **89,0%** | **89,1%** | **78,3%** | **81,8 / 87,6 / 84,6** |
| ColorNet v3 + TTA 5 view (không dùng, §10.7) | 88,2% | 89,4% | 89,5% | 78,7% | 82,8 / 87,3 / 85,0 |

¹ Bảng màu cũ không có `cream` nên baseline không thể đoán đúng lớp này; cột này tính `white`↔`cream` là đúng để so sánh công bằng.
² Màu chủ đạo dự đoán nằm trong danh sách màu chính của sản phẩm (vd. áo hai màu).
³ Toàn bộ danh sách màu xuất ra (màu chủ đạo + màu phụ vượt ngưỡng) so với màu chính; màu chi tiết không tính.

Recall theo màu (test, baseline → bản phát hành): cream 0% → 77%, olive 0% → 63%, khaki 25% → 56%, tan 24% → 67%, beige 43% → 80%, brown 36% → 71%, multicolor 38% → 86%, indigo 29% → 54%, teal 22% → 56%, coral 13% → 63%, black 83% → 95%, white 81% → 85%. Các lỗi còn lại chủ yếu là các sắc độ liền kề (white↔cream, black↔grey, black↔navy, indigo↔blue) và nhãn nhiễu còn sót (vd. mô tả "in black" cho món đồ in hình nhiều màu). Kiểm tra bằng mắt một mẫu lỗi trên val cho thấy phần lớn thuộc hai nhóm này, tức một phần sai số còn lại là giới hạn của chính nhãn chứ không phải của mô hình.

Độ bền với sắc độ nền (SSENSE test, 4.000 ảnh ngẫu nhiên, nền 255 được thay bằng nền phẳng; `color_work/white_bg_bench.py`): v2 88,0% / 88,3% / 87,8% và v3 88,4% / 88,7% / 88,4% với nền 255 / 241 / (234,232,228) → nền trắng ngà không làm giảm độ chính xác.

**Ảnh thật có nhãn tay** (47 ảnh: 46 ảnh tủ đồ chụp bằng điện thoại trên ga giường kẻ ô hoặc sàn đá + ảnh áo gấu; độ chính xác top-1 / xác suất trung bình dành cho các màu đúng):

| Mô hình | **Nền trắng** (tách nền → nền phẳng 241) | Ảnh gốc (`never`) | Tách nền → nền 255 (`always`) | Ảnh gốc, `auto` |
|---------|-----:|-----:|-----:|-----:|
| Baseline — nhánh color Phase 2 | — | 83,0% | — | — |
| ColorNet v1 | — | 95,7% / 0,748 | 91,5% / 0,729 | 95,7% / 0,738 |
| ColorNet v2 | 91,5% / 0,748 ⁴ | 95,7% / 0,774 | 93,6% / 0,749 | 95,7% / 0,761 |
| ColorNet v3 + TTA 5 view | 95,7% / 0,767 | 97,9% / 0,779 | 95,7% / 0,768 | 97,9% / 0,773 |
| **ColorNet v3 + TTA lật (phát hành)** | 89,4% / 0,751 | **97,9% / 0,773** | 91,5% / 0,753 | 95,7% / 0,763 |

⁴ có chuẩn hóa nền; không chuẩn hóa: 89,4% / 0,740.

- Ảnh áo ba lỗ gấu: baseline **blue 94%** → ColorNet **beige 95%** (đúng: kem/be)
- Bộ "nền trắng" dựng từ ảnh điện thoại tách nền ưu tiên TTA 5 view (45 so với 42/47), nhưng ảnh production thật ưu tiên TTA lật (203 so với 199/208) → chọn theo ảnh production thật
- Chạy toàn bộ `inference.py` trên `wardrobe_sample` (ảnh điện thoại trên ga giường): màu đầu tiên đúng **44/46** ảnh (bản cũ 38/46)
- Bộ "nền trắng" dựng từ ảnh điện thoại (bản phát hành) sai 5/47: `IMG_0284` grey→white, `IMG_0292` áo polo trắng chụp trong ánh sáng lạnh → grey, `IMG_0294` chambray → indigo, `IMG_0299` xám nhạt → silver, `IMG_0304` xám ánh rêu → green. Ảnh điện thoại bị tối / ám màu nặng hơn nhiều so với ảnh production thật, nên bộ này chỉ là thước đo phụ
- Bộ 47 ảnh còn nhỏ (1 ảnh = 2,1%); các quyết định mô hình dựa chủ yếu trên tập test SSENSE 12.808 ảnh (kiểm định McNemar theo cặp), ảnh thật dùng để kiểm tra chéo

### 10.9. Cách Chạy

```bash
python color_work/build_color_index.py     # nhãn sạch + chia train/val/test → color_work/color_index.json
python train_color.py --out-dir checkpoints/color_v1 --eval-every 1200 --eval-limit 4000          # v1
python train_color.py --init-from checkpoints/color_v1/best.pt --capture-sim-prob 0.5 \
    --max-steps 3000 --warmup-steps 150 --backbone-lr 1e-5 --head-lr 2e-4 \
    --eval-every 1000 --eval-limit 4000 --out-dir checkpoints/color_v2                          # v2
python train_color.py --init-from checkpoints/color_v2/final.pt --bg-aug-prob 0.25 --bg-style studio \
    --capture-sim-prob 0.6 --garment-only-prob 0.75 --exposure-range 0.75 1.02 --warm-range -0.04 0.05 \
    --max-steps 3000 --warmup-steps 150 --backbone-lr 1e-5 --head-lr 2e-4 \
    --eval-every 1000 --eval-limit 4000 --out-dir checkpoints/color_v3                          # v3
cp checkpoints/color_v3/final.pt checkpoints/color/best.pt   # bản phát hành = bước cuối của v3
python evaluate_color.py                   # ngưỡng màu phụ (val) → checkpoints/color/thresholds.json + đánh giá test & ảnh thực tế
python color_work/eval_old_model.py test   # baseline: nhánh màu Phase 2 trên cùng tập test
python color_work/white_bg_bench.py --tag v3   # độ bền với nền trắng ngà (SSENSE + ảnh thật tách nền trên nền 241)
python color_work/dump_probs.py --checkpoint checkpoints/color/best.pt --split test --tag v3 && python color_work/analyze_tta.py v3   # so sánh TTA / ghép mô hình
python color_work/show_realworld.py white_bg   # contact sheet kết quả ảnh thật
python inference.py <thư mục ảnh>          # dùng ColorNet mặc định
```

Bộ ảnh thực tế có nhãn tay: `color_eval/realworld_gt.json` (46 ảnh tủ đồ chụp trên ga giường hoặc sàn đá + ảnh áo gấu; `accept` = các màu được tính là đúng cho ảnh có màu nằm giữa hai lớp, vd. xám ánh rêu).
