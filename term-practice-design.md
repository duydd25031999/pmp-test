## 1. Mục tiêu & Nguyên tắc thiết kế

* **Mục tiêu:** Tự động hóa việc lưu trữ thuật ngữ PMP, nhắc lịch ôn tập cách quãng (Spaced Repetition), và tổ chức các phiên ôn tập tương tác dạng đối thoại cùng AI để kiểm tra mức độ hiểu sâu.
* **Nguyên tắc cốt lõi:**
* **Decoupled Architecture:** AI không đọc hoặc ghi trực tiếp vào tệp dữ liệu mà bắt buộc giao tiếp thông qua tầng trung gian (Python script).
* **Separation of Concerns:** Tách biệt hoàn toàn dữ liệu tĩnh (định nghĩa/ghi chú) khỏi dữ liệu động (lịch sử/tiến độ), và tách biệt Skill thiết lập khỏi Skill dẫn dắt ôn tập.
* **Context-driven & Depth-first:** Nạp ghi chú cá nhân (`Context`) làm bối cảnh gốc cho buổi học và ôn tập **từng term một** để đảm bảo chiều sâu đánh giá.

---

## 2. Kiến trúc dữ liệu (2 file CSV tách biệt)

### 2.1. File dữ liệu gốc: `terms.csv` (Tĩnh)

Lưu trữ từ điển thuật ngữ và điểm tựa kiến thức cá nhân. Người dùng có thể thoải mái bổ sung hoặc chỉnh sửa ghi chú mà không ảnh hưởng đến lịch sử ôn tập.

* `term_id` *(string/PK)*: Mã định danh duy nhất cho thuật ngữ.
* `term` *(string)*: Thuật ngữ PMP gốc bằng tiếng Anh.
* `vietnamese` *(string)*: Nghĩa dịch tiếng Việt (hỗ trợ dịch tự động).
* `context` *(text)*: Ghi chú cá nhân, ví dụ thực tế, hoặc liên hệ kiến thức do người dùng viết (làm "móc neo" để AI đặt câu hỏi đúng trọng tâm).

### 2.2. File theo dõi tiến độ: `term_reviews.csv` (Động)

Lưu trữ lịch ôn tập và mốc lặp lại của từng thuật ngữ. Chỉ được cập nhật thông qua Python script.

* `term_id` *(string/FK)*: Khóa ngoại liên kết tới `terms.csv`.
* `stage` *(int: 1 | 2 | 3)*: Giai đoạn lặp lại hiện tại của thuật ngữ.
* `last_reviewed_at` *(date)*: Ngày ôn tập gần nhất.
* `next_review_at` *(date)*: Ngày đến hạn ôn tập tiếp theo (do script tính toán).

---

## 3. Tầng trung gian (Python Script Middleware)

Đóng vai trò cổng giao tiếp duy nhất giữa AI và hệ thống file CSV, đảm bảo toàn vẹn dữ liệu và tối ưu token cho LLM:

* **`bulk_add_terms(terms_list)`**: Nạp thêm **nhiều term mới cùng lúc** vào `terms.csv` (kiểm tra trùng lặp, tự động sinh `term_id`) đồng thời khởi tạo dòng theo dõi tương ứng trong `term_reviews.csv` (mặc định `stage = 1`, sẵn sàng cho phiên học đầu tiên).
* **`get_due_terms(date)`**: Đọc `term_reviews.csv`, lọc ra các term có `next_review_at <= hôm nay` (hoặc chưa từng ôn), sau đó nối (join) với `terms.csv` để trả về đúng danh sách `term`, `vietnamese` và `context` của các term đó.
* **`commit_review_result(term_id, passed)`**: Nhận kết quả đánh giá đã được người dùng xác nhận từ AI, cập nhật `stage`, `last_reviewed_at`, tính toán `next_review_at` theo quy tắc **+7 ngày / +14 ngày**, và ghi đè an toàn vào `term_reviews.csv`.

---

## 4. Logic Lặp lại Cách quãng (Spaced Repetition)

Mỗi thuật ngữ đi qua **3 mốc luyện tập cố định**:

* **Mốc 1 (Lần đầu):** Thiết lập kiến thức nền tảng và kiểm tra Active Recall lần 1.
* **Mốc 2 (+7 ngày kể từ Lần 1):** Củng cố lại khái niệm và ngữ cảnh áp dụng.
* **Mốc 3 (+14 ngày kể từ Lần 2):** Kiểm tra độ nhớ dài hạn.

*(Gợi ý quy tắc mở rộng cần chốt trước khi code: xử lý thế nào khi chưa nhớ vững ở Mốc 2/3, và giới hạn số term tối đa mỗi phiên như 3–5 term/phiên để giữ chất lượng đối thoại.)*

---

## 5. Kiến trúc Module hóa bằng Skill

Hệ thống được chia làm 2 Skill độc lập để dễ bảo trì và nâng cấp:

1. **Setup Skill:** Quản lý cấu hình, kết nối môi trường, gọi script `bulk_add_terms()` khi cần nạp thêm thuật ngữ mới vào hệ thống.
2. **Review & Evaluation Skill:** Chuyên trách dẫn dắt phiên đối thoại ôn tập và đánh giá mức độ hiểu từng term. Việc tách riêng giúp tinh chỉnh cách hỏi đáp và đánh giá mà không ảnh hưởng luồng dữ liệu.

---

## 6. Luồng vận hành một phiên ôn tập (Review Session Flow)

1. **Khởi tạo & Nạp Context:** Người dùng kích hoạt Review Skill → Skill gọi Python script `get_due_terms()` → Nạp toàn bộ `context` của các term đến hạn làm bối cảnh cho phiên học (chỉ nạp phần cần thiết để tránh quá tải token).
2. **Gợi nhớ chủ động (Active Recall — Từng term một):** AI lần lượt đi từng term riêng biệt (không gộp chung). Mở đầu bằng câu hỏi mở yêu cầu giải thích bản chất, phân biệt với khái niệm dễ nhầm, hoặc liên hệ lại `context` cá nhân.
3. **Chốt điểm & Cập nhật dữ liệu (Commit):** Sau khi trao đổi từng term, AI hiển thị bản tóm tắt kết quả (đạt hay cần ôn lại) để người dùng xác nhận → Skill gọi script `commit_review_result()` để lưu `last_reviewed_at` và cập nhật `next_review_at` vào `term_reviews.csv`.
4. **Queue của phiên (anh thêm 20/12/2026):** các term đến hạn được xếp vào một queue (Skill setup hoặc Skill review tạo, chỉ sống trong cuộc trò chuyện). Term chưa đạt bị đẩy lại cuối queue và hỏi lại trong cùng phiên bằng câu hỏi khác; chỉ lượt đầu của term được commit, lượt hỏi lại không commit. Phiên kết thúc khi queue rỗng hoặc khi người dùng dừng.
