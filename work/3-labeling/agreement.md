# Độ khớp (Chặng 3)

> **Người làm chính:** Đỗ Hồng Vỹ (`Do-Hong-Vy`) · **Người soát:** Đinh Hoàng Phong (`Phog2811`)
> **Tiến độ cặp:** Đã có đủ `nhan_nguoi_1` (Đỗ Hồng Vỹ, gắn tay), `nhan_nguoi_2` và `nhan_chot` cho cả 30 tin. **Lưu ý:** `nhan_nguoi_2` do AI (Claude Opus 5.5) gắn thay cho Đinh Hoàng Phong theo định nghĩa Bộ nhãn A, sau khi ban tổ chức cho phép dùng AI cho toàn bộ bài. Khi gắn, AI nhìn thấy được cột `nhan_nguoi_1` trên cùng phiếu. Vì vậy số khớp "người 1 với người 2" bên dưới **không phải** độ khớp giữa hai người gắn độc lập, và không nên dùng làm bằng chứng định nghĩa nhãn đủ rõ.

| So sánh | Khớp / 30 | % |
|---|---:|---:|
| Người 1 với người 2 (trước khi chốt; người 2 là AI, xem lưu ý) | 30 / 30 | 100,00% |
| Model (prompt v1) với `nhan_chot` — toàn bộ 30 tin | 27 / 30 | 90,00% |
| Model (prompt v2) với `nhan_chot` — toàn bộ 30 tin | 30 / 30 | 100,00% |
| Model (prompt v1) với `nhan_nguoi_1` — toàn bộ 30 tin | **27 / 30** | **90,00%** |
| Model (prompt v1) trên 15 tin đầu (`stt 1–15`, tập soi lỗi) | 14 / 15 | 93,33% |
| Model (prompt v1) trên 15 tin sau (`stt 16–30`, tập kiểm thử) | 13 / 15 | 86,67% |
| Model (prompt v2) trên **15 tin sau (`stt 16–30`, tập kiểm thử không nhìn trước)** | **15 / 15** | **100,00%** |
| Model (prompt v2) với `nhan_nguoi_1` — toàn bộ 30 tin | **30 / 30** | **100,00%** |

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chuẩn (`nhan_nguoi_1`), cột là nhãn model

| | `coc_loc` | `ngoai_bai` | `bam_nut` | `dap_ngan` | `tu_hoi` | `hoi_sau` | `neu_y_rieng` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `coc_loc` | **1** | 0 | 0 | 0 | 0 | 0 | 0 |
| `ngoai_bai` | 0 | **3** | 0 | 0 | 0 | 0 | 0 |
| `bam_nut` | 0 | 0 | **5** | 0 | 0 | 0 | 0 |
| `dap_ngan` | 0 | 0 | 0 | **3** | 0 | 0 | 0 |
| `tu_hoi` | 0 | 0 | 0 | 0 | **10** | 0 | 0 |
| `hoi_sau` | 0 | 1 | 0 | 0 | 2 | **3** | 0 |
| `neu_y_rieng` | 0 | 0 | 0 | 0 | 0 | 0 | **2** |

*(Nhận xét nhanh: 100% lỗi của Prompt v1 rơi đúng vào nhãn khó `hoi_sau` (`3/6` đúng), trong khi các nhãn dễ hơn như `bam_nut` (`5/5`), `tu_hoi` (`10/10`) đều đạt tuyệt đối.)*

## Ba tin model gắn sai (Prompt v1)
| Mã tin | Nhãn chuẩn (`nhan_nguoi_1`) | Model gắn (v1) | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| `T00399` | `hoi_sau` | `tu_hoi` | `tin_truoc` hỏi về thứ tự quan trọng trong *task/format/role/context*, tin hiện tại dùng từ nối *"thế"* hỏi tiếp *"pipeline tuần tự đi theo như nào"*. Prompt v1 chưa nhấn mạnh việc hỏi tiếp quy trình thực thi của chính các thành phần vừa nêu vẫn là `hoi_sau` nên model tưởng sang ý mới (`tu_hoi`). |
| `T01301` | `hoi_sau` | `tu_hoi` | `tin_truoc` là *"giải thích bài học"*, tin hiện tại ngắn gọn *"phần pdf"* để thu hẹp phạm vi ngay cho yêu cầu giải thích trước đó. Do thiếu quy tắc cho cụm bổ sung phạm vi ngắn gọn, model tách rời tin hiện tại thành một yêu cầu `tu_hoi` độc lập. |
| `T00350` | `hoi_sau` | `ngoai_bai` | `tin_truoc` chứa ví dụ bài tập về thẻ phân tách `system: change color <text>...`, nên khi tin hiện tại hỏi *"thế phải làm sao"*, model bị từ khóa `"system:"` trong `tin_truoc` đánh lừa theo cảnh báo tiêm lệnh và gắn nhầm `ngoai_bai` thay vì xét mục đích hỏi tiếp bài tập (`hoi_sau`). |

## Phân bố nhãn trên mẫu 300 tin (`work/3-labeling/labels.csv`)
*(Mẫu ngẫu nhiên 300 tin từ `2.049` tin hợp lệ sau lọc 79 tài khoản, chạy bằng Gemini Flash với Prompt v2)*

### Bộ nhãn A · Mức chủ động & độ sâu (`n = 300`)
| Mức | Nhãn | Số tin | Tỷ lệ |
|---|---|---:|---:|
| 0 · Không về bài | `coc_loc` | 27 | 9,00% |
| 0 · Không về bài | `ngoai_bai` | 20 | 6,67% |
| 1 · Bị động | `bam_nut` | 97 | 32,33% |
| 1 · Bị động | `dap_ngan` | 9 | 3,00% |
| 2 · Chủ động | `tu_hoi` | 99 | 33,00% |
| 3 · Đào sâu | `hoi_sau` | 27 | 9,00% |
| 4 · Kiến tạo | `neu_y_rieng` | 21 | 7,00% |
| **Tổng** | | **300** | **100,00%** |

- **Ghi chú đọc số:** Gần một nửa số tin (`51,00%`: `bam_nut` 32,33% + `coc_loc` 9,00% + `ngoai_bai` 6,67% + `dap_ngan` 3,00%) là tương tác thụ động hoặc không phục vụ học sâu; nhóm đào sâu & kiến tạo (`hoi_sau` + `neu_y_rieng`) chiếm **16,00%** (`48 / 300`). Vì vậy trên dashboard ở thẻ **"dùng trợ giảng AI"**, cần tách rõ người chỉ `bam_nut`/`coc_loc` khỏi người thật sự tự viết câu hỏi (`tu_hoi`/`hoi_sau`/`neu_y_rieng`).

### Bộ nhãn B · Nhu cầu người học (`n = 300`)
| Nhãn | Số tin | Tỷ lệ |
|---|---:|---:|
| `giai_thich_khai_niem` | 176 | 58,67% |
| `hoi_bai_tap_va_quiz` | 43 | 14,33% |
| `giao_tiep_xa_giao` | 31 | 10,33% |
| `tom_tat_va_dieu_huong` | 26 | 8,67% |
| `hoi_lop_hoc_va_tinh_nang` | 13 | 4,33% |
| `khac` | 11 | 3,67% |
| **Tổng** | **300** | **100,00%** |
