"""Text units shared by narration, captions and validation (stdlib only)."""
import re

CJK = r"[\u3400-\u9fff\uf900-\ufaff]"
TOKEN = re.compile(CJK + r"|[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*|[^\s]", re.UNICODE)


def is_zh(language):
    return str(language).lower().startswith(('zh', 'cmn'))


def language_for(spec):
    language = spec.get('language')
    if language:
        if not (is_zh(language) or str(language).lower().startswith('en')):
            raise ValueError('Built-in narration supports zh-CN and en; use external audio for other languages.')
        return language
    return 'zh-CN' if any(re.search(CJK, x['text']) for x in spec['lines']) else 'en-US'


def units(text, language='zh-CN'):
    if not is_zh(language):
        return text.split()
    result = []
    for token in TOKEN.findall(text):
        if re.fullmatch(r'[^\w\s]+', token) and result:
            result[-1] += token
        else:
            result.append(token)
    return result


def normalized(text):
    return ''.join(c for c in text.casefold() if c.isalnum())


def join_caption(parts, chinese=False):
    if not chinese:
        return ' '.join(parts)
    result = ''
    for part in parts:
        if result and result[-1].isascii() and result[-1].isalnum() and part[0].isascii() and part[0].isalnum():
            result += ' '
        result += part
    return result


def rate_limits(spec, language):
    values = spec.get('rate_range', [220, 320] if is_zh(language) else [200, 225])
    lo, hi = map(float, values)
    if not 0 < lo <= hi:
        raise ValueError('rate_range must contain two positive ascending numbers')
    return lo, hi
