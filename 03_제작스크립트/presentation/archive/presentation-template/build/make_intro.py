from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import json

root = Path('C:/workspace/Ticket_Guard/output/presentation-template')
out = root / 'deliverables' / 'intro-animation'
out.mkdir(parents=True, exist_ok=True)
sources = root / 'deliverables' / 'news-scraps'
W, H = 1280, 720
PURPLE = '#7162D9'
INK = '#16171E'
MUTED = '#5A5C6B'
font_path = 'C:/Windows/Fonts/malgun.ttf'
bold_path = 'C:/Windows/Fonts/malgunbd.ttf'

def font(size, bold=False):
    return ImageFont.truetype(bold_path if bold else font_path, size)

def centered(draw, text, y, size, color=INK, bold=False):
    draw.text((W / 2, y), text, font=font(size, bold), fill=color, anchor='mt')

def news_frame(title, filename, attribution):
    canvas = Image.new('RGB', (W, H), '#F0EEFC')
    draw = ImageDraw.Draw(canvas)
    centered(draw, title, 35, 34, PURPLE, True)
    picture = Image.open(sources / filename).convert('RGB')
    picture = ImageOps.contain(picture, (1100, 520), Image.Resampling.LANCZOS)
    canvas.paste(picture, ((W - picture.width) // 2, 105 + (520 - picture.height) // 2))
    centered(draw, attribution, 663, 19, MUTED)
    return canvas

frames = [
    news_frame('매크로를 악용한 티켓 선점과 암표 거래', '01_연합뉴스_매크로암표_20260311.jpg', '출처: 연합뉴스 · 2026.03.11. | 매크로로 아이돌 공연 티켓 싹쓸이…70억대 암표상 일당 검거'),
    news_frame('부정 예매를 분석하고 예방할 필요', '02_정부합동보도자료_매크로예방_20260512.jpg', '출처: 문화체육관광부·경찰청 합동 보도자료 · 2026.05.12.'),
]
logo_frame = Image.new('RGB', (W, H), '#F0EEFC')
logo = Image.open('C:/workspace/Ticket_Guard/docs/images/ticketguard-logo.png').convert('RGBA')
logo = ImageOps.contain(logo, (310, 310), Image.Resampling.LANCZOS)
logo_frame.paste(logo, ((W - logo.width) // 2, 105), logo)
d = ImageDraw.Draw(logo_frame)
centered(d, 'TicketGuard', 455, 64, INK, True)
centered(d, '예매 행동 데이터로 이상 징후를 확인하다', 555, 30, PURPLE, True)
frames.append(logo_frame)

for i, frame in enumerate(frames, 1):
    frame.save(out / f'intro-{i:02}.png')
palette_frames = [f.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE) for f in frames]
settings = dict(save_all=True, append_images=palette_frames[1:], duration=[2500,2500,2500], disposal=2, optimize=False)
palette_frames[0].save(out / 'TicketGuard_intro_once.gif', **settings)
palette_frames[0].save(out / 'TicketGuard_intro_loop.gif', loop=0, **settings)

checks = []
for name in ['TicketGuard_intro_once.gif', 'TicketGuard_intro_loop.gif']:
    with Image.open(out / name) as gif:
        durations=[]
        for i in range(gif.n_frames):
            gif.seek(i)
            durations.append(gif.info['duration'])
        assert gif.n_frames == 3 and durations == [2500, 2500, 2500]
        assert gif.size == (1280, 720)
        checks.append({'name':name,'frames':gif.n_frames,'durations_ms':durations,'loop':gif.info.get('loop','once'),'bytes':(out/name).stat().st_size})
(out / '사용안내.txt').write_text('TicketGuard 도입 애니메이션\n\n권장 파일: TicketGuard_intro_once.gif\n보도 1 → 보도 2 → TicketGuard 로고, 각각 2.5초. 한 번 재생 후 마지막 로고 유지.\n반복용 파일: TicketGuard_intro_loop.gif\n\nPPT 삽입 → 그림 → 이 장치에서 GIF를 선택하고 슬라이드 쇼로 재생하세요.\n편집 화면은 첫 프레임만 보일 수 있습니다. 실제 발표 환경에서 슬라이드 쇼 재생을 확인하세요.\n크기: 1280×720 (16:9). intro-01~03.png는 개별 정지 화면입니다.\n\n출처\nhttps://www.yna.co.kr/view/AKR20260311076400060\nhttps://www.mcst.go.kr/site/s_notice/press/pressView.jsp?pMenuCD=0302000000&pSeq=22423\n', encoding='utf-8-sig')
print(json.dumps(checks,ensure_ascii=False))
