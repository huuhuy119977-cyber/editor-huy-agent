# Agent Edit Video: Editor Huy

Hai agent:
- **EH Xưởng Dựng** = thư mục `D:\Editor Huy`: dựng video mới, viết kịch bản, phân tích source, xây skill.
- **EH Hậu Kỳ** = thư mục `D:\EDIT VIDEO CLAUDE\VIDEO-XUAT` (tên cũ Editor Huy Studio): xem, sửa, dựng lại video đã giao.

Agent dựng video người nói (quảng cáo, livestream, chia sẻ kiến thức) chạy trong Claude Code trên máy Windows của anh Huy.
Xếp theo khung 7 trang "Hướng dẫn Marketer tự xây Agent Edit Video". Kế hoạch và trạng thái từng chức năng: [`planning.md`](planning.md).

## Kho GitHub (CÔNG KHAI, anh chọn ngày 01/12/2026)
| Kho | Chứa | Thư mục trên máy |
|---|---|---|
| [`editor-huy-agent`](https://github.com/huuhuy119977-cyber/editor-huy-agent) (kho này) | `CLAUDE.md`, `planning.md`, `references\`, `workflows\`, hướng dẫn, nhật ký dựng | `D:\Editor Huy` |
| [`editor-huy-skills`](https://github.com/huuhuy119977-cyber/editor-huy-skills) | 50+ skill (`SKILL.md`, mã xử lý, mẫu, font) | `D:\EDIT VIDEO CLAUDE\SKILLS-AI` |

Hai kho để công khai: ai có link cũng xem được. Vì vậy trước mỗi lần commit phải kiểm tra:
**Không đưa lên GitHub:** video gốc, video xuất, source, ảnh storyboard có hình khách, thư viện cài đặt (`.venv`, `node_modules`), file `.dll/.exe`, khoá API, mật khẩu, token. Thông tin nội bộ của khách (giá nhập, chiết khấu chưa công bố, số liệu ads, hợp đồng) không ghi vào file được commit.

## Mở dự án
Claude, tab Code, New session, chọn thư mục `D:\Editor Huy`. Chi tiết: [`HUONG-DAN.md`](HUONG-DAN.md).

## Giao việc mẫu
```
Hãy sử dụng Agent Edit Video để thực hiện yêu cầu sau:
- Dự án hoặc đường dẫn file: D:\EDIT VIDEO CLAUDE\VIDEO-GOC\abc.mp4
- Thương hiệu: HTOP
- Công việc cần làm: dựng video quảng cáo 9:16 cho Facebook Reels
- Những điều cần giữ nguyên: giữ 100% lời, giữ nhạc gốc
```

## Thư mục trên máy (giữ theo quy ước cũ)
| Việc | Nơi lưu |
|---|---|
| Video gốc | `D:\EDIT VIDEO CLAUDE\VIDEO-GOC\` |
| Làm việc từng video | `D:\EDIT VIDEO CLAUDE\VIEC-DANG-LAM\<ngày-tên>\` |
| Video đã giao (sửa trên agent EH Hậu Kỳ) | `D:\EDIT VIDEO CLAUDE\VIDEO-XUAT\<tên> (Editor Huy)\` |
| Tư liệu (ảnh, font, footage, logo, nhạc, SFX) | `D:\EDIT VIDEO CLAUDE\TU-LIEU\` |
| Công cụ (ffmpeg, node, Python) | `D:\EDIT VIDEO CLAUDE\TOOLS\` |

## Cài lại trên máy mới
1. Cài Git, ffmpeg, Node, Python 3.12.
2. Tải 2 kho về: `editor-huy-agent` vào `D:\Editor Huy`, `editor-huy-skills` vào `D:\EDIT VIDEO CLAUDE\SKILLS-AI`.
3. Chạy `cap-nhat-skill.ps1` để tạo liên kết skill.
4. Cài thư viện riêng của từng skill theo `SKILL.md` của skill đó (vd. `effects` cần `.venv`, các skill motion cần `npm install`).

## Cập nhật phiên bản
Sửa skill hoặc công thức → chạy thử → em commit kèm mô tả ngắn → push. Bản ổn định gắn tag `v1.0.0`, `v1.1.0`...
