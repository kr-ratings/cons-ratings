"""구독해야 본문을 읽을 수 있는 매체의 기사 거르기(사이트를 보는 사람이 눌러도 읽을 수 없는 링크를 싣지 않는다).

- 구글 뉴스 RSS 는 매체 이름(source)만 주고 링크는 news.google.com 이므로 이름으로 거르고, 직접 링크는 주소로도 거른다.
- 유료 기사를 먼저 내더라도 곧 전문을 무료로 여는 매체(딜사이트, 인베스트조선, 마켓인, 넘버스 등)는 거르지 않는다.
- 매체를 더하거나 뺄 때는 아래 두 표만 고친다. 시공사 · 데이터센터 저장소에 같은 파일을 둔다.
"""
import re

NAMES = re.compile(
    r"딜북\s?뉴스|코어비트|Corebeat|^\s*더벨\s*$|thebell|"
    r"^\s*SPI(\s|$)|서울\s?프라퍼티\s?인사이트|Seoul Property Insight|"
    r"프리미엄\s?콘텐츠|IB\s?토마토|아이비토마토", re.I)
HOSTS = re.compile(
    r"^https?://([\w-]+\.)*(dealbook\.co\.kr|corebeat\.co\.kr|thebell\.co\.kr|seoulpi\.(io|co\.kr)|"
    r"premium\.naver\.com|ibtomato\.com)([:/?#]|$)", re.I)


def free_ok(src, url="") -> bool:
    """True = 실어도 되는 기사(유료 매체가 아님). src: 매체 이름, url: 기사 주소."""
    return not (NAMES.search(src or "") or HOSTS.search(url or ""))
