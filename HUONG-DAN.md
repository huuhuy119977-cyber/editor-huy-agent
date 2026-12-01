# Hướng dẫn dùng dự án "Editor Huy"

## Dự án gồm gì
```
D:\Editor Huy\
├─ .claude\skills\      51 skill (junction trỏ về D:\EDIT VIDEO CLAUDE\SKILLS-AI)
├─ CLAUDE.md            quy trình edit + nên dùng skill nào cho việc gì
├─ .mcp.json            máy chủ SFX "sfxmint" (chép từ D:\EDIT VIDEO CLAUDE)
├─ cap-nhat-skill.ps1   đồng bộ khi anh thêm/xoá skill ở thư mục gốc
└─ HUONG-DAN.md         file này
```
Video gốc, file làm việc và video xuất vẫn để như cũ trong `D:\EDIT VIDEO CLAUDE\` (VIDEO-GOC, VIEC-DANG-LAM, VIDEO-XUAT).

Các skill này **chỉ hiện khi mở dự án Editor Huy**. Mở thư mục khác thì Claude không thấy chúng.

## Mở dự án lần đầu
1. Mở ứng dụng Claude, chọn tab **Code**.
2. Bấm **New session** (phiên mới).
3. Ở ô chọn thư mục phía dưới khung chat, chọn **D:\Editor Huy** (lần đầu bấm "Choose folder" rồi duyệt tới `D:\Editor Huy`).
4. Nếu app hỏi có tin thư mục này không, chọn **Trust**.
5. Nếu app hỏi có bật máy chủ MCP "sfxmint" không, chọn cho phép (nó dùng để tìm hiệu ứng âm thanh).
6. Gõ `/` trong khung chat: anh sẽ thấy các skill như `/video-dieu-phoi`, `/bo-short-doc`... là đã kết nối được.

Từ lần sau, `D:\Editor Huy` sẽ nằm sẵn trong danh sách thư mục gần đây, chỉ cần chọn lại.

## Mỗi lần edit một video mới
1. Chép video gốc vào `D:\EDIT VIDEO CLAUDE\VIDEO-GOC\`.
2. Tab Code → **New session** → chọn thư mục **D:\Editor Huy**. Mỗi video nên là một phiên riêng để không lẫn nội dung.
3. Gõ yêu cầu, ví dụ:
   - `/video-dieu-phoi D:\EDIT VIDEO CLAUDE\VIDEO-GOC\abc.mp4 - short 9:16, chủ đề ..., phong cách sang`
   - hoặc gọi thẳng: `/bo-short-doc`, `/bo-quang-cao`, `/bo-cat-short`, `/bo-youtube-dai`, `/bo-giai-thich`
   - không nhớ tên skill thì cứ mô tả bằng lời, Claude sẽ tự chọn skill.
4. Claude tạo thư mục `D:\EDIT VIDEO CLAUDE\VIEC-DANG-LAM\<ngày-tên-video>\` để làm, và xuất video ra `D:\EDIT VIDEO CLAUDE\VIDEO-XUAT\`.
5. Có thể đổi tên phiên trong thanh bên theo tên video để sau dễ tìm lại.

## Khi thêm hoặc xoá skill
Chép skill mới (thư mục có `SKILL.md`) vào `D:\EDIT VIDEO CLAUDE\SKILLS-AI\`, rồi chuột phải `D:\Editor Huy\cap-nhat-skill.ps1` → **Run with PowerShell**. Script tự tạo hoặc xoá liên kết. Sau đó mở phiên mới.

## Lưu ý
- **Đừng đổi tên hoặc chuyển** `D:\EDIT VIDEO CLAUDE\SKILLS-AI`: liên kết sẽ hỏng. Nếu buộc phải chuyển, sửa dòng `$src` trong `cap-nhat-skill.ps1`, xoá thư mục `.claude\skills` rồi chạy lại script.
- Xoá `D:\Editor Huy` **không** làm mất skill gốc (chỉ mất liên kết). Nhưng đừng xoá từng file bên trong `.claude\skills\<tên>`: đó chính là file gốc.
- Sửa skill ở đâu cũng là sửa bản gốc trên ổ D.
