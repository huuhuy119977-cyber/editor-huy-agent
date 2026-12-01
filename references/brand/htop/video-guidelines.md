# HTOP: quy chuẩn dựng video

> **Đã duyệt lần 1** (01/12/2026). Rút từ video 1 đã giao (`htop-tuyen-dai-ly_ngu-coc_video1`, phong cách quang-cao-ugc). Màu và font: anh chốt giữ như video 1 (vàng `#FFD400`, Montserrat) cho tới khi có bộ nhận diện chính thức.
> Luật chung của anh (không chữ đỏ, không icon/emoji/sticker, zoom tối giản, SFX nhẹ…) luôn áp dụng; file này chỉ ghi phần riêng của HTOP.

## Logo
- Mẫu nhận diện: vương miện các vạch tia + chữ H cách điệu 3 vạch có đường lượn ôm quanh, chữ "HTOP" in hoa có chân mảnh. Màu vàng champagne, ánh vàng nhạt.
- **Chưa có file logo gốc** (PNG nền trong hoặc SVG). Đang có: `assets\logo-tren-tuong-tham-khao.png` (cắt từ khung hình tường văn phòng, **chỉ để tham khảo, không dùng trên video**).
- Logo chìm, thẻ mở, thẻ kết: chỉ gắn khi anh dặn trong lần dựng đó.

## Màu sắc
| Vai trò | Mã | Nguồn |
|---|---|---|
| Vàng nhấn (từ khoá, chữ nhấn, nhãn ưu đãi) | `#FFD400` | **Anh chốt** 01/12/2026 |
| Chữ chính | `#FFFFFF` trắng | **Anh chốt** |
| Nền bảng chữ, thanh ưu đãi | `#0C0C0E` độ mờ khoảng 75% | **Anh chốt** |
| Hồng tường văn phòng | khoảng `#C0909F` | Đo từ khung hình, chỉ để tham khảo, không dùng làm màu chữ |

Chưa có bộ nhận diện chính thức của HTOP; không tự đổi sang màu logo.

## Font
- **Montserrat ExtraBold** (`D:\EDIT VIDEO CLAUDE\TU-LIEU\FONT\montserrat\`) cho thanh ưu đãi, bảng chữ, phụ đề in hoa. Anh chốt 01/12/2026.

## Bố cục 9:16 cho Facebook Reels ads (video 1)
| Lớp | Vị trí theo chiều cao | Ghi chú |
|---|---|---|
| Vùng che phía trên của Reels | 0–14% | Không đặt chữ |
| **Thanh ưu đãi cố định** | ~14,4% (276px trên 1920) | Xuất hiện từ giây 0 đến hết. "HTOP TUYỂN ĐẠI LÝ · NGŨ CỐC NHẬT" + nhãn vàng chữ đen "CHIẾT KHẤU ĐẾN 40%". Mã tạo: `assets\thanh_uu_dai.py` |
| Bảng chữ nhấn | đỉnh ở 16,5–20% | Nền tối bo góc, dòng 1 trắng, dòng 2 vàng hiện sau |
| Phụ đề | 60,5% | 1 dòng in hoa trắng viền đen, từ khoá vàng |
| Vùng che phía dưới (caption, nút) | dưới ~75% | Không đặt chữ quan trọng |

## Nhịp dựng và hình (video 1)
- Phong cách: quang-cao-ugc. Giữ 100% lời, giữ nhạc gốc.
- Zoom rất nhẹ (1,04–1,07), 4 lần trong 87 giây. Chuyển cảnh flash/dip ngắn ở mốc đổi nhóm sản phẩm.
- Cảnh trám đúng lúc nhắc sản phẩm: granola, cơm cháy, táo đỏ, người mẫu thời trang, chai dầu gội bùn khoáng.
- Đoạn lợi ích: hiệu ứng `apple-toggles` 3 công tắc ("Chiết khấu đến 40% / Đủ giấy tờ hợp lệ / Dễ quay vòng vốn"), màu `#FFD400`, đặt vùng trên.
- Đoạn "nhiều KOL tin dùng": chuỗi cảnh người nổi tiếng dùng sản phẩm.
- Kết: đóng băng khung cuối + thẻ "INBOX NGAY / NHẬN CHÍNH SÁCH ĐẠI LÝ".
- SFX: 11 tiếng pop/whoosh −22 dB, mỗi tiếng ở đầu một bảng chữ hoặc chuyển cảnh.

## Bối cảnh, hình ảnh có sẵn trong source
- Phòng họp tối màu (người nói ngồi bàn gỗ) → mở đầu, đặt vấn đề.
- Tường hồng logo HTOP + bàn bày đủ sản phẩm → giới thiệu hệ sinh thái. Khung này nên giữ logo trong hình.
- Cảnh sản phẩm cận, người mẫu thời trang, người nổi tiếng dùng sản phẩm.
