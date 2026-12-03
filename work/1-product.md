# Chặng 1 · Hiểu sản phẩm

> **Phân công:** Bản đồ dấu vết, dùng thử & chụp ảnh Snoop, Kết luận nhịp do **Đỗ Hồng Vỹ** (`Do-Hong-Vy`) thực hiện · Core Action Card do **Đinh Hoàng Phong** (`Phog2811`) thực hiện · Hai thành viên soát chéo lẫn nhau.

## Bản đồ dấu vết (Bước 1)

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| 1. Đăng nhập và mở màn hình `Lớp học AI` (`D01 · AI & LLM Foundation`), chọn `Ngày 1` | `02_app_sessions.csv`: `logged_in`, `session_started`, `view_opened` | `ma_hv`, `thoi_diem_vn`, `thiet_bi`, `man_hinh` (`classroom`) | **Nói được:** Học viên đã vào app lúc nào, thiết bị nào, mở màn hình nào. **Không nói được:** Có học thật hay mở tab rồi bỏ đi; ngoài ra nếu giữ nguyên tab qua nhiều ngày thì không sinh `session_started` mới. |
| 2. Xem bài giảng video/slide, dừng, tua và chuyển tab | `04_video_events.csv`: `video_opened`, `video_segments_flushed`, `video_seeked`, `video_ended` | `video`, `ngay_hoc`, `cac_doan_da_xem`, `ly_do_ghi` (`pause`, `hidden`, `unmount`, `ended`), `tua_tu_giay`, `tua_den_giay`, `toc_do_phat` | **Nói được:** Các đoạn giây trình phát đã phát và lúc học viên tua/ẩn tab. **Dễ nói sai:** `video_ended` nổ cả khi người học tua thẳng tới cuối video (`87` cặp trong log tua tới cuối dù xem thực tế `< 80%`), và các đoạn phát ghi lại khi chạy nền/treo tab vẫn không chứng minh học viên thật sự nhìn và hiểu bài. |
| 3. Trả lời câu hỏi bật lên giữa video (hoặc tua qua câu hỏi) | `04_video_events.csv`: `tua_qua_cau_hoi` (trong `video_seeked`); `05_tutor_chat.csv`: `cau_hoc_vien_viet` | `tua_qua_cau_hoi`, `dang_lam_bai`, `cau_hoc_vien_viet` (`"Vì sao mình chọn sai câu này?"`) | **Nói được:** Có tua vượt qua mốc câu hỏi hay không, và có bấm nút hỏi Snoop khi làm sai hay không. **Không nói được:** Log hiện không có bảng riêng ghi nhận học viên chọn đúng hay sai ở mỗi câu hỏi giữa video nếu họ không bấm nút hỏi lại Snoop. |
| 4. Bôi đen chữ trên slide bấm `Hỏi tutor` & tự gõ hỏi `@Snoop` | `05_tutor_chat.csv`: `kieu = question` | `ma_tin`, `ngay_hoc`, `vi_tri_trong_video_giay`, `agent_duoc_goi`, `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `do_tre_ms` | **Nói được:** Học viên hỏi ở giây thứ mấy của bài và nội dung câu hỏi. **Không nói được / Dễ nhầm:** App tự điền câu `"giải thích giúp mình đoạn này trong bài giảng: ..."` khi bấm nút trên slide nên không có cột cờ tách riêng giữa *bấm nút* và *tự viết*; đồng thời không ghi nhận cảm nhận "đã hiểu hay chưa" sau khi đọc câu trả lời của Snoop. |
| 5. Đợi bạn học AI (`Naveen Thinking`) tự lên tiếng theo mốc bài và trả lời | `06_ai_classmate_messages.csv` (lời AI hiện ra) & `05_tutor_chat.csv` (`kieu = reply` hoặc `mention`) | `agent`, `loi_ai_ma`, `kenh` (`video_discussion_reply`), `dang_tra_loi_loi_ai_ma`, `cau_hoc_vien_viet` | **Nói được:** Bạn học AI đã kích hoạt lời thoại ở giây nào và học viên có phản hồi lại hay không. **Không nói được:** Nếu học viên đọc lời gợi ý của Naveen/Ducky và tự suy nghĩ trong đầu mà không gõ trả lời thì log chỉ thấy sự kiện thụ động ở file `06`. |
| 6. Mở tab `Sổ hiểu bài`, viết lại ý chính bằng lời mình và bấm `Nhờ Snoop nhận xét`, hoặc bấm `Nghe lại` / mở `Bảng thẻ` | `07_notebook_entries.csv` (bản lưu cuối) & `08_notebook_events.csv` (`so_hieu_bai_opened`, `so_hieu_bai_reviewed`, `so_hieu_bai_nghe_lai`, `so_hieu_bai_bang_the_opened`) | `module`, `y_chinh`, `hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet`, `che_do` (`viet` / `on_tap`) | **Nói được:** Ai chỉ mở xem sổ, ai thật sự viết ý chính và ai bấm nhờ Snoop nhận xét nhiều lần để sửa lại. **Không nói được:** `07_notebook_entries.csv` chỉ lưu bản viết cuối cùng, không lưu lịch sử từng bản nháp trước khi sửa; các lần sửa giữa chừng chỉ suy ra gián tiếp qua `so_lan_nho_nhan_xet`. |
| 7. *(Tính năng mới trên app 3/12 chưa có trong data xuất 30/11)* `Chuỗi ngày học` (Streak), `Ghi chú của bạn` (ghi chú tự do trong sổ), nút `Ghi vào sổ` khi bôi đen slide, `Ghi chú của Dino` | **Không có trong data xuất ngày `30/11/2026`** | *(Chưa có cột/file tương ứng)* | **Không nói được từ log hiện tại:** Các thao tác mới này chưa được xuất trong 8 file CSV nên không đo được hành vi ghi chú tự do hay động lực giữ streak từ bộ data hiện có. |

**Câu hỏi Snoop và câu trả lời** (ảnh chụp): ![](./img/snoop-1.png)

- **Bài đang mở:** `D01 · AI & LLM Foundation` — `Ngày 1 · AI là gì, và vì sao đến giờ mới bùng nổ` (Slide 2/39: *Bản đồ thuật ngữ*).
- **Câu hỏi gửi `@Snoop`:** *"Trong bản đồ thuật ngữ AI, Machine Learning, GenAI và LLM, sự khác nhau cốt lõi giữa Machine Learning truyền thống (như lọc thư rác) và Generative AI là gì ạ?"*
- **Câu Snoop trả lời:** Giải thích trực diện theo 2 trục **đầu ra** (ML truyền thống trả ra *nhãn* như lọc spam = discriminative; GenAI tạo *nội dung mới* như đoạn văn, code, ảnh = generative), kèm trích dẫn đúng **Phần 1, mốc `02:20` và `03:27`** (có nút nhảy timestamp) và lưu ý *"hình lồng nhau chỉ để dễ nhớ, đừng hiểu là các tầng tuyệt đối"*.
- **Câu trả lời đó có giúp bạn hiểu không, vì sao:** **Có, giúp hiểu rất nhanh và đúng trọng tâm**, vì Snoop không định nghĩa sách giáo khoa dài dòng mà đối chiếu trực tiếp bằng ví dụ trong chính slide đang xem (lọc thư rác vs tạo nội dung mới), giải thích thêm lưu ý tránh hiểu nhầm sơ đồ lồng nhau và gắn nút quay lại đúng giây `02:20` / `03:27` để kiểm chứng ngay trên bài giảng.

## Core Action Card (Bước 2)
<!-- Phần của Đinh Hoàng Phong (Phog2811) -->

**Core job của người học:**

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | | | |
| Xem video | | | |
| Trợ giảng AI | | | |
| Sổ hiểu bài | | | |

## Kết luận nhịp (Bước 3)
*(Đỗ Hồng Vỹ thực hiện)*

> Với người học Preclass, core action **xem bài giảng trước buổi lớp (kết hợp hỏi AI / viết Sổ hiểu bài khi vướng)** thường xảy ra **theo từng đợt học bài mới của lớp (2–3 ngày cao điểm đầu tuần/giữa tuần hoặc ngay trước buổi học), chứ không rải đều mỗi ngày**, vì **người học chỉ mở Preclass khi tới lịch mở module mới và chuẩn bị cho buổi học kế tiếp**. Vì vậy nhịp đo hợp là **theo tuần hoặc theo từng đợt học (`ngay_hoc` / tuần học)**, không phải **tỷ lệ dùng hằng ngày (DAU)**.

**Quan sát từ `02_app_sessions.csv` và `04_video_events.csv` (trên 2.036 tài khoản lớp học hợp lệ):**
- **Tập trung rõ theo đợt ngày mở bài & đầu tuần, giảm mạnh cuối tuần:** Trong `02_app_sessions.csv`, số người học hoạt động cao nhất vào **Thứ Hai (`311` người)** và **Thứ Ba (`267` người)**, giảm hơn một nửa vào **Thứ Bảy (`148` người)** và **Chủ Nhật (`145` người)**. Xét chuỗi ngày tháng 11 (đợt lớp `AI20K Level 3-4`, tạo tài khoản `05/11`), lượng người học bùng lên thành từng sóng rõ rệt: `09–10/11` đạt đỉnh **176–180 người/ngày** rồi hạ xuống **22–44 người/ngày** vào cuối tuần trước khi bật lại **115 người/ngày** vào `16/11` và `27/11`.
- **Nội dung từng `ngay_hoc` trong `04_video_events.csv` được xem đuổi theo tiến độ bài mới:** Mỗi `ngay_hoc` đều có 2–3 ngày cao điểm rõ nét nối tiếp nhau (ví dụ `ngay_hoc 1` đỉnh vào `09–10/11` với `163` và `132` người; `ngay_hoc 3` đỉnh `10–11/11` với `74` và `68` người; `ngay_hoc 5` đỉnh `12–13/11` với `82` và `43` người; `ngay_hoc 8` đỉnh `16–17/11` với `90` và `42` người). Trong ngày, người học tập trung vào buổi sáng (`06–11h`: **413** người), buổi chiều (`12–17h`: **375** người) và buổi tối (`18–23h`: **305** người). Nếu đánh giá bằng DAU, một học viên chăm chỉ chỉ vào app 2–3 lần/tuần đúng lịch bài mới sẽ bị coi nhầm là "người dùng kém".
