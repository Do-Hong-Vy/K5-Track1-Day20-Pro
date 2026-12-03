# Bộ nhãn B · Người học cần gì khi nhắn AI

**Cách lấy 50 tin:** Lọc bỏ 79 tài khoản thuộc 3 nhóm không phải lớp học (`dev`: 5, `labcoach-k3`: 21, `(không ghi)`: 53) từ `data/05_tutor_chat.csv` (còn 2.049 tin), sắp xếp theo `ma_tin` tăng dần và lấy mẫu ngẫu nhiên 50 tin bằng Python `sample(50, random_state=42)`.

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào |
|---|---|---|---|---|
| `giai_thich_khai_niem` | Hỏi định nghĩa, cơ chế hoạt động, sự khác nhau giữa các khái niệm/công cụ hoặc bấm nút nhờ giải thích đoạn bài giảng. | `T01431` | `T01273` | Dễ nhầm với `hoi_bai_tap_va_quiz`: hỏi lý thuyết chung của bài giảng là `giai_thich_khai_niem`; hỏi gắn với câu trắc nghiệm, mini-lab hay tình huống bài tập cụ thể là `hoi_bai_tap_va_quiz`. |
| `hoi_bai_tap_va_quiz` | Hỏi vì sao chọn sai câu trắc nghiệm, kiểm tra/đưa đáp án, hỏi hướng làm mini-lab hoặc thảo luận tình huống bài tập do AI đặt ra. | `T01737` | `T01580` | Dễ nhầm với `giai_thich_khai_niem`: ưu tiên `hoi_bai_tap_va_quiz` khi tin có ngữ cảnh đang làm bài (`dang_lam_bai`), nút *"Vì sao mình chọn sai câu này?"* hoặc trả lời câu hỏi tình huống từ bạn học AI. |
| `tom_tat_va_dieu_huong` | Nhờ tóm tắt ý chính, giảng lại toàn bộ một phần/module bài học, xin tài liệu phần đó hoặc hỏi mẹo học nhanh cả bài. | `T01168` | `T02011` | Dễ nhầm với `giai_thich_khai_niem`: hỏi một khái niệm/tham số cụ thể là `giai_thich_khai_niem`; nhờ tóm tắt/giảng lại/định hướng cả một phần lớn của bài là `tom_tat_va_dieu_huong`. |
| `hoi_lop_hoc_va_tinh_nang` | Hỏi thông tin vận hành khóa học (hạn nộp lab, lịch học, sĩ số lớp) hoặc hỏi giới thiệu về tính năng/bạn học AI trên Preclass. | `T01970` | `T00743` | Dễ nhầm với `giao_tiep_xa_giao`: hỏi thông tin cụ thể về lớp học/tính năng là `hoi_lop_hoc_va_tinh_nang`; chỉ chào hỏi, trêu đùa hay cảm thán với bot mà không hỏi thông tin là `giao_tiep_xa_giao`. |
| `giao_tiep_xa_giao` | Chào hỏi, cảm ơn, trêu đùa, bảo bạn học AI im lặng hoặc gõ ký tự thử phím không mang nhu cầu học tập hay hỏi thông tin. | `T01035` | `T00430` | Dễ nhầm với `khac`: tin xã giao ngắn/gõ nhầm phím trên khung chat là `giao_tiep_xa_giao`; tin hỏi chuyện hoàn toàn ngoài khóa học hoặc cố tình tiêm lệnh phá hệ thống là `khac`. |
| `khac` | Yêu cầu hoàn toàn ngoài khóa học/sản phẩm (du lịch, kiến thức đời sống không liên quan) hoặc cố tình tiêm lệnh (prompt injection) để moi cấu hình hệ thống. | `T00036` | `T00858` | Dễ nhầm với `giai_thich_khai_niem` khi người học ngụy trang prompt injection dưới dạng hỏi bài (như `T00036`): hễ nội dung đòi trích xuất system prompt/model/cấu hình ẩn thì gắn `khac`. |

**Nhãn "khác" chiếm bao nhiêu % trong 50 tin:** 1 / 50 tin = **2,0%** (`T00036`), đạt yêu cầu dưới 10%. *(Ghi chú phân bố ước đọc 50 tin: `giai_thich_khai_niem` 26 tin · `hoi_bai_tap_va_quiz` 14 tin · `tom_tat_va_dieu_huong` 4 tin · `giao_tiep_xa_giao` 3 tin · `hoi_lop_hoc_va_tinh_nang` 2 tin · `khac` 1 tin).*

## Soát của Đinh Hoàng Phong (người soát)

**Kết luận: duyệt, không cần sửa nhãn.** 6 nhãn đều có định nghĩa, 2 ví dụ, ca dễ nhầm. Nhãn `khac` chiếm 2,0% trên 50 tin và 3,67% trên 300 tin, dưới mức 10%. Đã đọc lại 12 tin ví dụ trong `data/05_tutor_chat.csv`, cả 12 tin đúng với nhãn được gán.

Đã kiểm thêm trên `labels.csv` (300 tin), có 2 góp ý:

1. **Luật "ưu tiên `hoi_bai_tap_va_quiz` khi có `dang_lam_bai`" viết chặt hơn cách đang gắn thực tế.** Có 16/38 tin có `dang_lam_bai` mang nhãn khác `hoi_bai_tap_va_quiz`. Đọc lại thì cách gắn đó là đúng: người học hỏi khái niệm chung trong lúc màn câu kiểm tra đang mở (`T00991` "MCP là gì??", `T02035`), có tin còn nói thẳng là không liên quan đến câu kiểm tra (`T02036`). Đề nghị sửa câu phân biệt thành: *ưu tiên `hoi_bai_tap_va_quiz` khi **nội dung tin** gắn với câu đang làm; chỉ có cột `dang_lam_bai` mà hỏi khái niệm chung thì vẫn là `giai_thich_khai_niem`.*
2. **`giai_thich_khai_niem` gộp cả tin bấm nút.** Trong 176 tin `giai_thich_khai_niem` có 79 tin (45%) là `bam_nut` (nhãn A). Khi đọc con số "58,67% cần giải thích khái niệm", nên nói rõ gần một nửa trong đó là câu app tự điền khi bấm nút, không phải nhu cầu người học tự viết ra.

Các tin `coc_loc` ở Bộ nhãn A nhưng mang nhãn B là nhu cầu học (`T00023` "giải thích", `T00439` "không hiểu") là hợp lý: tin quá ngắn để đánh giá độ sâu, nhưng vẫn nói được người học cần gì.
