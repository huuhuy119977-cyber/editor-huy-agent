"""Thanh ưu đãi cố định cho video tuyển đại lý HTOP (Facebook Reels ads: đặt dưới vùng che 14% phía trên).
  python -I thanh_uu_dai.py out.png
Chuẩn hiển thị: nền tối bo góc, chữ trắng + vàng, nhãn vàng chữ đen; không icon, không chữ đỏ.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

FONT = r"D:\EDIT VIDEO CLAUDE\TU-LIEU\FONT\montserrat\Montserrat-ExtraBold.otf"
W, H, Y = 1080, 1920, 276            # 276px = 14,4% chiều cao
WHITE, YELLOW, DARK = (255, 255, 255, 255), (255, 212, 0, 255), (12, 12, 14, 190)
parts = [("HTOP ", YELLOW), ("TUYỂN ĐẠI LÝ · ", WHITE), ("NGŨ CỐC NHẬT", YELLOW)]
nhan = "CHIẾT KHẤU ĐẾN 40%"
im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
f = ImageFont.truetype(FONT, 30); fb = ImageFont.truetype(FONT, 27)
tw = sum(d.textlength(t, font=f) for t, _ in parts); bw = d.textlength(nhan, font=fb) + 30
padx, h, gap = 24, 70, 16
total = padx + tw + gap + bw + 10
x0 = (W - total) / 2
d.rounded_rectangle([x0, Y, x0 + total, Y + h], radius=18, fill=DARK)
d.rounded_rectangle([x0, Y + h - 5, x0 + total, Y + h], radius=3, fill=(255, 212, 0, 200))
x = x0 + padx; cy = Y + h / 2 - 2
for t, col in parts:
    d.text((x, cy), t, font=f, fill=col, anchor="lm"); x += d.textlength(t, font=f)
bx = x + gap
d.rounded_rectangle([bx, Y + 12, bx + bw, Y + h - 15], radius=14, fill=YELLOW)
d.text((bx + bw / 2, cy), nhan, font=fb, fill=(10, 10, 10, 255), anchor="mm")
im.save(sys.argv[1]); print("ok", int(total), "px")
