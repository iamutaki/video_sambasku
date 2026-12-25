"""Private, per-platform publication records. Missing metrics are never zero-filled."""
from datetime import datetime, timedelta, timezone
import json
import math
import re

PLATFORMS = ('tiktok', 'instagram', 'youtube', 'facebook')
WINDOWS = {'24h': 24, '72h': 72, '7d': 168}
COUNTS = ('views', 'shares', 'saves', 'comments', 'profile_visits', 'followers', 'clicks', 'installs')
METRICS = COUNTS + ('retention_3s_pct', 'completion_pct', 'search_pct', 'avg_watch_s')
REVIEWS = ('observation', 'next_change', 'decision')
FORMATS = ('utama', 'singkat', 'kuis', 'story', 'poster', 'carousel')


def empty():
    return {'version': 1, 'posts': []}


def timestamp(value):
    dt = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if dt.utcoffset() is None or dt > datetime.now(timezone.utc):
        raise ValueError('Expected a real timestamp with UTC offset, not in the future')
    return dt


def validate(data):
    if (not isinstance(data, dict) or set(data) != {'version', 'posts'} or
            data['version'] != 1 or not isinstance(data['posts'], list)):
        raise ValueError('Expected performance schema v1')
    keys = set()
    for post in data['posts']:
        key = (post['platform'], post['format'], post['variant'])
        if (key in keys or key[0] not in PLATFORMS or key[1] not in FORMATS or
                not re.fullmatch('[A-Za-z0-9_-]{1,30}', key[2])):
            raise ValueError('Duplicate or invalid platform, format or variant')
        keys.add(key)
        start = timestamp(post['published_at'])
        if set(post) - {'platform', 'format', 'variant', 'published_at', 'snapshots', 'review', 'duration_s'}:
            raise ValueError('Unexpected post field')
        if 'duration_s' in post and (type(post['duration_s']) not in (float, int)
                                     or not 0 < post['duration_s'] < math.inf):
            raise ValueError('Invalid duration')
        snapshots = post['snapshots']
        if not isinstance(snapshots, dict) or set(snapshots) - WINDOWS.keys():
            raise ValueError('Expected 24h, 72h or 7d')
        for k, snap in snapshots.items():
            elapsed = timestamp(snap['measured_at']) - start
            if elapsed < timedelta(hours=WINDOWS[k]):
                raise ValueError('Measurement is earlier than the requested window')
            if not set(snap) - {'measured_at'} or set(snap) - {'measured_at', *METRICS}:
                raise ValueError('Provide at least one supported metric')
            for field in snap.keys() - {'measured_at'}:
                x = snap[field]
                if (type(x) not in (float, int) or not 0 <= x < math.inf
                        or (field in COUNTS and type(x) is not int)
                        or (field.endswith('_pct') and x > 100)):
                    raise ValueError('Invalid value for ' + field)
        if 'review' in post:
            review = post['review']
            if ('7d' not in snapshots or set(review) != set(REVIEWS)
                    or not all(isinstance(v, str) and v.strip() for v in review.values())
                    or review['decision'] not in ('keep', 'test', 'stop')):
                raise ValueError('A review needs a 7d snapshot, observation, next_change and keep/test/stop')


def save(path, data):
    validate(data)
    temp = path.with_suffix('.json.tmp')
    temp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    temp.replace(path)


def read(path):
    data = json.loads(path.read_text()) if path.is_file() else empty()
    validate(data)
    return data


def summary(post):
    row = dict(post)
    row['snapshots'] = {}
    start = timestamp(post['published_at'])
    for k, snap in post['snapshots'].items():
        s = row['snapshots'][k] = dict(snap)
        s['elapsed_h'] = round((timestamp(s['measured_at']) - start).total_seconds() / 3600, 1)
        if snap.get('views'):
            for field in ('shares', 'saves', 'comments', 'clicks', 'installs'):
                if field in snap:
                    s[field + '_per_1k'] = round(snap[field] * 1000 / snap['views'], 2)
        if post.get('duration_s') and 'avg_watch_s' in snap:
            s['watch_pct'] = round(100 * snap['avg_watch_s'] / post['duration_s'], 1)
    row['due'] = {k: (start + timedelta(hours=h)).isoformat() for k, h in WINDOWS.items()
                  if k not in post['snapshots']}
    return row
