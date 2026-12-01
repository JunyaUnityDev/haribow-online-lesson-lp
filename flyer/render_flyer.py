from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import qrcode as qr_lib
import os

# ---- Canvas ----
W, H      = 2480, 3508
PHOTO_H   = 1600
INFO_H    = 2880
PAD       = 130

# ---- Colors ----
BG_LIGHT  = (242, 236, 226)
BG_DARK   = (38, 24, 14)
TERRA     = (180, 110, 72)
TERRA_L   = (210, 150, 105)
WHITE     = (255, 252, 245)
BEIGE_TXT = (220, 210, 198)

# ---- Fonts ----
F9 = "/System/Library/Fonts/ヒラギノ角ゴシック W9.ttc"
F8 = "/System/Library/Fonts/ヒラギノ角ゴシック W8.ttc"

def f(path, size, index=0):
    return ImageFont.truetype(path, size, index=index)

# ================================================================
# PERFORMANCE PHOTO
# ================================================================
PERF_SRC = "/Users/apple/Downloads/A43E92DD-C81C-489E-9C8C-E01237F4C16F.JPEG"
if not os.path.exists(PERF_SRC):
    # 元写真が無い時はLPのヒーローポスターで代用（解像度は落ちる）
    PERF_SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "images", "hero-poster.jpg")
    print(f"[warn] 元のパフォーマンス写真が無いため代用: {PERF_SRC}")
perf = Image.open(PERF_SRC).convert("RGB")
pw, ph = perf.size
perf = perf.resize((W, int(ph * W / pw)), Image.LANCZOS)
perf_h = perf.size[1]

crop_top  = max(0, (perf_h - PHOTO_H) // 3)
perf_crop = perf.crop((0, crop_top, W, crop_top + PHOTO_H))

overlay = Image.new("RGBA", (W, PHOTO_H), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
gs = int(PHOTO_H * 0.52)
for y in range(gs, PHOTO_H):
    t = (y - gs) / (PHOTO_H - gs)
    a = int(220 * (t ** 1.15))
    od.line([(0, y), (W, y)], fill=(*BG_DARK, a))

perf_final = Image.alpha_composite(perf_crop.convert("RGBA"), overlay).convert("RGB")

# ================================================================
# QR CODE
# ================================================================
QR_SIZE = 440
qr = qr_lib.QRCode(box_size=12, border=2,
                    error_correction=qr_lib.constants.ERROR_CORRECT_M)
qr.add_data("https://online.haribow.com/")
qr.make(fit=True)
qr_img = qr.make_image(fill_color=BG_DARK, back_color=BG_LIGHT).convert("RGB")
qr_img = qr_img.resize((QR_SIZE, QR_SIZE), Image.LANCZOS)

# ================================================================
# CANVAS
# ================================================================
canvas = Image.new("RGB", (W, H), BG_LIGHT)
canvas.paste(perf_final, (0, 0))
draw = ImageDraw.Draw(canvas)

draw.rectangle([(0, PHOTO_H), (W, INFO_H)], fill=BG_DARK)

# ================================================================
# ZONE 1: PHOTO TEXT
# ================================================================
f_lbl = f(F8, 58)
lbl = "HARIBOW ONLINE SCHOOL"
lw = draw.textlength(lbl, font=f_lbl)
draw.text(((W - lw) // 2, 90), lbl, font=f_lbl, fill=TERRA_L)

f_catch = f(F9, 210)
for i, line in enumerate(["続けられる、", "ダブルダッチ。"]):
    lw = draw.textlength(line, font=f_catch)
    draw.text(((W - lw) // 2, PHOTO_H - 620 + i * 248), line, font=f_catch, fill=WHITE)

f_sub = f(F8, 60)
sub = "世界一のダブルダッチチームHARIBOWのオンラインスクール"
sw = draw.textlength(sub, font=f_sub)
draw.text(((W - sw) // 2, PHOTO_H - 108), sub, font=f_sub, fill=BEIGE_TXT)

# ================================================================
# ZONE 2: DARK INFO
# ================================================================
f_tag  = f(F8, 46)
f_name = f(F9, 148)
f_ttl  = f(F8, 56)
f_item = f(F8, 56)

# ---- TEAM（個人ではなくチームを主語にする） ----
y = PHOTO_H + 110
draw.text((PAD, y), "TEAM", font=f_tag, fill=TERRA)
y += 66

draw.text((PAD, y), "HARIBOW", font=f_name, fill=WHITE)
y += 165

draw.text((PAD, y), "世界一のダブルダッチチーム", font=f_ttl, fill=BEIGE_TXT)
y += 88

draw.line([(PAD, y), (W - PAD, y)], fill=TERRA, width=2)
y += 50

# ACHIEVEMENTS（チームの実績）
draw.text((PAD, y), "ACHIEVEMENTS", font=f_tag, fill=TERRA)
y += 64

for c in [
    "Double Dutch Contest World 2025  優勝（世界一）",
    "Britain's Got Talent 2024  ゴールデンブザー獲得",
    "NBA Global Games Abu Dhabi 2024  出演",
]:
    draw.text((PAD + 10, y), "·  " + c, font=f_item, fill=WHITE)
    y += 80

y += 24
draw.line([(PAD, y), (W - PAD, y)], fill=TERRA, width=2)
y += 50

# WHAT YOU GET（ロードマップが先頭。フィードバックはプラン限定）
draw.text((PAD, y), "WHAT YOU GET", font=f_tag, fill=TERRA)
y += 64

for feat in [
    "技を順番に練習するロードマップ（合格で次の技へ）",
    "コレオライブラリ（振付49本）・技辞典・毎月の記事",
    "毎月の動画アドバイスは、フィードバックプランで",
]:
    draw.text((PAD + 10, y), "·  " + feat, font=f_item, fill=WHITE)
    y += 80

# ================================================================
# ZONE 3: CTA
# ================================================================
y_cta = INFO_H + 88

draw.text((PAD, y_cta), "月額", font=f(F8, 64), fill=TERRA)
y_cta += 82

f_price = f(F9, 225)
draw.text((PAD, y_cta), "¥ 2,000", font=f_price, fill=BG_DARK)
# （税込）から は価格の右に小さく配置
tw = int(draw.textlength("¥ 2,000", font=f_price))
draw.text((PAD + tw + 22, y_cta + 8), "（税込）から", font=f(F8, 58), fill=TERRA)
draw.text((PAD, y_cta + 248),
          "· ロードマッププラン ¥2,000　· フィードバックプラン ¥3,000",
          font=f(F8, 46), fill=BG_DARK)
draw.text((PAD, y_cta + 316),
          "· クレジットカード自動引き落とし　· いつでも退会可能",
          font=f(F8, 46), fill=BG_DARK)

# QR
qr_x = W - PAD - QR_SIZE
qr_y = INFO_H + 120     # ラベルがCTA zone内に収まるよう下げる
canvas.paste(qr_img, (qr_x, qr_y))

qtxt = "詳細・申込はこちら"
f_qr = f(F8, 52)
qtw = int(draw.textlength(qtxt, font=f_qr))
draw.text((qr_x + (QR_SIZE - qtw) // 2, qr_y - 70), qtxt, font=f_qr, fill=BG_DARK)

url = "online.haribow.com"
f_url = f(F8, 42)
utw = int(draw.textlength(url, font=f_url))
draw.text((qr_x + (QR_SIZE - utw) // 2, qr_y + QR_SIZE + 16), url, font=f_url, fill=TERRA)

# ================================================================
# SAVE
# ================================================================
out = os.path.join(os.path.dirname(__file__), "flyer_online_lesson.png")
canvas.save(out, "PNG")
print(f"Saved: {out}  ({W}x{H})")
