# Hoạch định Agent Edit Video: Editor Huy

> **Trạng thái: ĐÃ DUYỆT** (lập và duyệt ngày 01/12/2026). Bộ khung đã tạo: `references\`, `workflows\`, mục "Agent Edit Video" trong `CLAUDE.md`.
> Khung theo tài liệu "Phần 3. Hướng dẫn Marketer tự xây Agent Edit Video cho riêng mình" (7 trang).
> Nguyên tắc: không xây lại từ đầu. Lấy dự án Editor Huy đang chạy làm gốc, xếp vào khung 7 trang và chỉ xây phần còn thiếu.

## 1. Bối cảnh (em tổng hợp từ nhật ký dựng, anh sửa giúp chỗ sai)

| Mục | Hiện trạng |
|---|---|
| Người dùng | Anh Huy. Dựng video cho các thương hiệu khách và cho kênh Editor Huy (@editorhuy) |
| Thương hiệu đã làm | Dầu gội MUD (bùn khoáng): quảng cáo UGC, livestream KOL, Black Friday, freeship. HTOP ngũ cốc: tuyển đại lý (B2B). BS Lượng: kênh sức khoẻ thận và tiểu đường. SUPPRO CERNA: dinh dưỡng cho người tiểu đường |
| Dạng video chính | Video người nói 9:16 (quảng cáo bán hàng, livestream cắt lại, chia sẻ kiến thức), dài 60–160 giây |
| Nền tảng | Facebook Reels, TikTok (chạy ads thu khách và phân phối tự nhiên) |
| Quy trình hiện tại | Anh đưa video gốc (thường đã cắt sẵn), em dựng theo skill `editor-huy`, giao thư mục video trong `VIDEO-XUAT`, anh xem và sửa trên Editor Huy Studio |
| Gu đã chốt | Không chữ đỏ, không icon, emoji, sticker. Zoom tối giản, luôn thấy sản phẩm. Bảng chữ cách ≥6s. SFX whoosh/pop nhẹ. Giữ 90–100% lời. Không storyboard trừ khi anh yêu cầu |

## 2. Đối chiếu 10 skill của tài liệu với hệ thống hiện có

Trạng thái: **Đã kiểm thử** = đã chạy trên video thật của anh · **Một phần** = có công cụ rời nhưng chưa thành quy trình · **Chưa xây**.

| # | Skill theo tài liệu | Trang | Đang có | Trạng thái | Việc cần làm |
|---|---|---|---|---|---|
| 1 | Nghiên cứu video cùng ngành | 03 | `reverse-engineer-anything`, `reference-to-motion`, `phong-cach-theo-chu-de` (học từ kênh Mike Like Design), kết nối dữ liệu TikTok | Một phần | Xây quy trình thu thập, có mã video, lưu vào `references/video-samples/` |
| 2 | Phân tích kịch bản | 03 | `TONG-HOP-CONTENT-THEO-LINH-VUC.md`, `video-marketing-playbook` | Chưa xây | Đúc kết công thức hook, mạch, CTA vào `references/script-formulas/` |
| 3 | Phân tích cách dựng | 03 | `KIEN-THUC-EDIT-TU-WEB.md`, 5 phong cách trong `editor-huy`, bộ `phong-cach-theo-chu-de` | Một phần | Chuẩn hoá thành công thức có mã và phiên bản trong `references/formulas/` |
| 4 | Phát triển kỹ thuật dựng | 03 | `effects` (59 hiệu ứng, đã dùng nhiều), `motion2code`, `video-hieu-ung-nang-cao` | Đã kiểm thử | Thêm danh mục tài nguyên `catalog.csv` (nguồn, quyền dùng, cách dùng) |
| 5 | Viết kịch bản | 04 | Skill kịch bản riêng cho BS Lượng (thận, tiểu đường) và SUPPRO CERNA | Một phần | Xây skill kịch bản dùng chung, đọc kho công thức và thông tin thương hiệu |
| 6 | Phân tích và chọn lọc source | 05 | Phiên âm và dò cảnh trong `editor-huy`, `video-thu-thap-phan-canh` | Một phần | Lưu danh mục cảnh, Tag, transcript, ảnh đại diện thành file để skill sau dùng lại |
| 7 | Lập Storyboard | 05 | Có trong `editor-huy` | Đã kiểm thử | Giữ luật của anh: chỉ làm khi anh yêu cầu (khác tài liệu, xem mục 5) |
| 8 | Edit Video | 05 | `editor-huy` + `hien_thi.py` + `dong_goi.py` + Studio, cùng các bộ `bo-*` | Đã kiểm thử | Không cần xây thêm. Chỉ ghi rõ chức năng nào đã chạy trên video thật |
| 9 | Tái sử dụng: tách clip, đổi tỉ lệ | 05 | `bo-cat-short` (video dài thành nhiều short), `luancut` có chọn 9:16/16:9 | Một phần | Thêm chức năng đổi tỉ lệ 4:5, 1:1, 16:9 cho video đã dựng |
| 10 | Đánh giá hiệu quả video | 06 | Kết nối TikTok Ads, Meta Ads, dữ liệu TikTok (chưa dùng) | Chưa xây | Xây skill đọc số liệu thật, lưu báo cáo vào `performance/` |

Phần việc chung:

| Hạng mục | Trang | Trạng thái | Ghi chú |
|---|---|---|---|
| Bộ khung, `CLAUDE.md` | 01 | Đã có | Bổ sung bảng trạng thái và dẫn tới file này |
| Bộ nhận diện thương hiệu | 02 | Một phần | Có brand kit Editor Huy (logo tạm). Chưa có hồ sơ từng thương hiệu khách |
| Thư mục dự án, lưu trữ | 02 | Đã có | Theo quy ước cũ, xem mục 3. Chưa có quy ước lưu lên Google Drive |
| Workflow nối các skill | 07 | Một phần | `video-dieu-phoi` đang làm việc này. Chưa có thư mục `workflows/` |
| README, GitHub | 07 | Chưa có | **Máy chưa cài Git** |

## 3. Cấu trúc thư mục: giữ nguyên, chỉ thêm phần thiếu

Tài liệu cho phép giữ tên đang chạy, không đổi tên chỉ để giống sơ đồ.

| Thư mục theo tài liệu | Dùng chỗ hiện có | Thêm mới? |
|---|---|---|
| `CLAUDE.md`, `planning.md` | `D:\Editor Huy\` | `planning.md` (file này) |
| `.claude/skills/` | `D:\Editor Huy\.claude\skills\` (junction về `SKILLS-AI`) | Không |
| `references/brand/` | | Có: `D:\Editor Huy\references\brand\<thuong-hieu>\` |
| `references/video-samples/`, `script-formulas/`, `formulas/` | | Có: trong `D:\Editor Huy\references\` |
| `assets/` | `D:\EDIT VIDEO CLAUDE\TU-LIEU\` (ảnh, font, footage, logo, nhạc, SFX) | Chỉ thêm `catalog.csv` |
| `tools/` | `D:\EDIT VIDEO CLAUDE\TOOLS\` | Không |
| `workflows/` | | Có: `D:\Editor Huy\workflows\` |
| `projects/<VID>/` | `VIDEO-GOC\` (gốc), `VIEC-DANG-LAM\<ngày-tên>\` (làm việc), `VIDEO-XUAT\<tên> (Editor Huy)\` (giao) | Có thể thêm `brief\analysis\` và `performance\` trong thư mục làm việc |

## 4. Thứ tự xây (đã sắp lại theo câu trả lời của anh ngày 01/12/2026)

Anh tốn thời gian nhất ở **kịch bản** và **dựng**, nên hai việc này được làm trước.

1. **Hồ sơ thương hiệu HTOP** (trang 02): `references/brand/htop/`. Lấy thông tin ban đầu từ video HTOP đã dựng (`htop-tuyen-dai-ly_ngu-coc_video1`), phần thiếu thì hỏi anh.
2. **Kho công thức kịch bản và skill viết kịch bản** (skill 1, 2, 5): nghiên cứu video cùng ngành của HTOP (ngũ cốc, thực phẩm, tuyển đại lý), rút ra công thức, rồi xây skill kịch bản dùng chung. Skill đọc hồ sơ của đúng thương hiệu đang làm.
3. **Phân tích source có lưu lại** (skill 6): lưu transcript, danh mục cảnh, Tag để dựng nhanh hơn, sửa và dựng lại không phải phân tích lại.
4. **Kho công thức dựng** (skill 3): chuẩn hoá các phong cách đã dùng thành công thức có mã, có phiên bản.
5. **Đánh giá hiệu quả** (skill 10): anh xem được số liệu ads, nên xây khi có video HTOP đã chạy.
6. **Tách clip, đổi tỉ lệ** (skill 9): làm sau, khi cần đăng nhiều kênh.
7. **Workflow, README** (trang 07). GitHub chờ anh quyết định (xem mục 6).

## 4b. Quy tắc hồ sơ thương hiệu

- Mỗi thương hiệu một thư mục riêng `references/brand/<ma-thuong-hieu>/`, **không dùng chung, không trộn lẫn**: màu, font, logo, ưu đãi, câu chữ, công thức riêng của thương hiệu nào nằm trong thư mục thương hiệu đó.
- Khi dựng hoặc viết kịch bản, chỉ đọc hồ sơ của thương hiệu đang làm. Không lấy thông tin (giá, ưu đãi, cam kết, câu chữ) của thương hiệu này đưa sang thương hiệu khác.
- Kho công thức dùng chung (`script-formulas/`, `formulas/`) chỉ chứa cấu trúc không gắn thương hiệu. Công thức riêng của một thương hiệu lưu trong hồ sơ của thương hiệu đó.
- Bắt đầu với HTOP. Thương hiệu mới thì tạo hồ sơ mới khi anh có dự án.

## 5. Chỗ khác tài liệu (giữ theo luật của anh)

- Tài liệu bắt buộc duyệt Storyboard trước khi dựng. Anh đã bỏ bước này từ 24/11/2026. Em giữ luật của anh, chỉ làm Storyboard khi anh yêu cầu.
- Tài liệu dặn lưu phiên bản `v01_draft`, `v02_review`. Hiện em giao theo thư mục `(Editor Huy)` và dựng lại tại chỗ. Cần anh chốt có giữ các bản cũ khi dựng lại không.

## 6. Câu trả lời của anh (01/12/2026)

| Câu hỏi | Trả lời |
|---|---|
| Thương hiệu làm hồ sơ trước | **HTOP**. Dự án mới thì bổ sung sau. Các hồ sơ tách riêng, không lẫn nhau |
| Việc tốn thời gian nhất | **Kịch bản và dựng** |
| Nơi lưu source, thành phẩm | Tạm thời chỉ trên ổ D. Chưa dùng Google Drive |
| Đưa lên GitHub | Đã đưa lên ngày 01/12/2026, **để công khai** theo quyết định của anh: `huuhuy119977-cyber/editor-huy-agent`, `huuhuy119977-cyber/editor-huy-skills` |
| Số liệu quảng cáo | Anh xem được |

## 7. Bảng theo dõi chức năng

Cập nhật mỗi khi một chức năng đổi trạng thái.

| Chức năng | Trạng thái | Ngày cập nhật | Ghi chú |
|---|---|---|---|
| Edit video người nói (`editor-huy`) | Đã kiểm thử | 01/12/2026 | Khoảng 12 video MUD, HTOP |
| Sửa, dựng lại trên Studio | Đã kiểm thử | 01/12/2026 | 2 video đã đóng gói |
| Hiệu ứng điểm nhấn (`effects`) | Đã kiểm thử | 01/12/2026 | |
| Storyboard | Đã kiểm thử | 01/12/2026 | Chỉ làm khi anh yêu cầu |
| Hồ sơ thương hiệu HTOP | Đã duyệt lần 1 | 01/12/2026 | 3 file + assets. Còn vài mục [?] (tên gói táo đỏ, granola, kênh TikTok, CTA bán lẻ). Kiểm thử thật khi dựng video HTOP tiếp theo |
| Hồ sơ thương hiệu MUD | Chưa xây | | Hồ sơ riêng, không gộp vào HTOP (anh chốt 01/12/2026) |
| Phân tích source có lưu lại (`source-analysis`) | Đang thử | 01/12/2026 | `phan_tich_source.py` + `gan_tag.py`. Chạy thử trên `VIDEO-GOC\Ngũ Cốc` (3 file, 50 cảnh): sửa 4 lỗi tự phát hiện (phiên âm ảo, báo lặp nhầm, lời trùng, tên riêng); lưu đệm chạy lại 37s, giữ Tag. Chưa dùng trong một lần dựng thật |
| Tách clip, đổi tỉ lệ | Một phần | | `bo-cat-short` có, đổi tỉ lệ chưa có |
| Nghiên cứu video cùng ngành | Đang thử | 01/12/2026 | 19 quảng cáo tuyển sỉ từ Thư viện quảng cáo Meta; tải và phiên âm 8 video (5 có lời nói). Làm tay, chưa đóng gói thành skill |
| Kho công thức kịch bản | Đang thử | 01/12/2026 | `kb-si-tuyen-dai-ly.md` v0.2: 6 công thức hướng sỉ (v0.1 anh đã duyệt). Chưa có công thức bán lẻ |
| Kho công thức dựng | Một phần | | |
| Viết kịch bản (`kich-ban-video`) | Đang thử | 01/12/2026 | Skill + `dem_chu.py`. Đã chạy thử 1 chủ đề HTOP 45s (`VIEC-DANG-LAM\2026-12-01-thu-kich-ban-htop-chiet-khau`): công cụ đếm chữ bắt được bản v1 quá ngắn, v2 đạt. Chưa dùng cho video quay thật |
| Đánh giá hiệu quả | Chưa xây | | |
| GitHub | Đã kiểm thử | 01/12/2026 | Git đã cài, đã push 2 kho công khai |
| Workflow, README | Một phần | 01/12/2026 | Có README; `workflows\` mới có khung |
