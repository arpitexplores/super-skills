#!/usr/bin/env python3
"""Read-only, offline line search of pinned Super Skills prompts and internal guidance.

This helper is optional research support, never a replacement for loading the full
selected master prompt. It uses only Python's standard library, creates no files,
and makes no network requests.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

REFERENCE_FILES = (
    'references/file-handover.md',
    'references/integration-recovery.md',
    'references/design-quality-acceptance.md',
    'references/device-and-responsive-testing.md',
    'references/routing-rules.md',
    'references/project-continuity-and-review.md',
    'references/privacy-and-data-governance.md',
    'references/specialist-policy.md',
    'references/update-policy.md',
    'references/automation-polling-reliability.md',
    'references/marketing-evidence-experiment-acceptance.md',
    'references/marketing-execution-handoff-acceptance.md',
    'references/creative-references.md',
    'references/creative-writing.md',
    'references/sound-and-picture.md',
    'references/instagram-organic.md',
    'references/release-slo-gate-acceptance.md',
    'references/seo-url-acceptance.md',
    'references/journey-measurement.md',
    'references/ai-operations-acceptance.md',
    'references/value-proposition-canvas.md',
    'references/website-content-strategy.md',
    'references/content-quality-acceptance.md',
    'references/project-budget.md',
    'references/technology-selection.md',
    'references/engineering-change-review.md',
    'references/financial-model-checks.md',
    'references/caching-and-database-strategy.md',
    'references/request-latency-diagnosis.md',
    'references/competitive-review-acceptance.md',
)
WORD = re.compile(r'[\w]+', re.UNICODE)
STOPWORDS = frozenset('a an and are as at be by for from how in into is it of on or our the to using with'.split())


# Expand only short, complete queries. A qualifier such as "contract" or
# "app" changes the intent. Keep literal hits and the caller's source scope.
PHRASES = (
    (r'(?:resume (?:a )?project|fresh (?:chat|thread)|pick up where we left off|continue (?:a )?project)', 'resume from evidence'),
    (r'(?:conflicting (?:records|documents)|changed requirements)', 'conflicting records and changing requirements'),
    (r'(?:late receipts?|cancelled work)', 'late receipts and cancelled work'),
    (r'(?:check |review )?(?:spreadsheets?|slide decks?|presentations?|file handover|workbooks?)', 'final checks for documents'),
    (r'(?:missed webhooks?|duplicate webhooks?|webhook retr(?:y|ies)|integration recovery)', 'recovering a provider integration'),
    (r'(?:audio editing|edit(?:ing)? audio|edit (?:an )?interview)', 'audio editor'),
    (r'(?:(?:make |edit |plan )?(?:a )?(?:personal |faceless |travel )?vlogs?|short form (?:video|stories)|(?:edit|make) (?:a )?(?:reel|short))', 'short-form stories and personal vlogs'),
    (r'(?:(?:make |design |plan )?(?:a )?(?:seamless|connected|panoramic|continuous) carousels?|continuous collage|slice a carousel|carousel (?:text|lettering|headings))', 'seamless carousels and connected strips'),
    (r'(?:(?:social(?: media)?|image|video|reel|shorts?|instagram|tiktok|carousel|story|youtube shorts|pinterest|facebook) safe (?:areas?|zones?)|feed (?:overlay|preview)s?|reel cover crop|caption safe areas?)', 'social safe areas and feed previews'),
    (r'(?:motion tracking|track a moving (?:object|subject)|footage continuity|match footage)', 'footage continuity and motion tracking'),
    (r'(?:natural sound|location audio|room tone|ambient sound)', 'natural sound and location audio'),
    (r'(?:(?:crooked|distorted|uneven) (?:photo|picture|video) (?:frame|border)s?|(?:keep|keeping) (?:a )?(?:photo|picture|photograph) in proportion|(?:photo|picture) frame proportions?)', 'keeping a picture in proportion'),
    (r'(?:sam ?2(?: 1)?(?: video cutouts?)?|video cutout (?:tools?|memory use)|(?:automatic )?(?:object|subject) separation|(?:local )?video segmentation)', 'choosing a video cutout tool'),
    (r'(?:(?:separate|separating|isolate|cut out) (?:a )?moving (?:object|subject|person)|remove (?:a )?video background|video background removal|(?:select (?:a )?whole (?:person|subject)|track (?:a )?single (?:object|person)) in (?:a )?video)', 'separating a moving subject'),
    (r'(?:(?:flickering|soft) (?:video |cutout )?edges|(?:moving|video) (?:subject|object) cutouts?|(?:video|cutout) mask flicker)', 'separating a moving subject'),
    (r'(?:hand and object tracking|track (?:a )?held object|hand cutout gaps?|fingers holding (?:a )?product|hand release in (?:a )?video)', 'hands and held objects'),
    (r'(?:(?:video )?tracking (?:through|after) occlusion|(?:object|subject|person) disappears behind (?:a )?(?:wall|door|pillar|tree|car)|recover (?:a )?track after occlusion)', 'recovering a lost track'),
    (r'(?:video cutout halos?|motion blur masks?|hair mask in (?:a )?video|video (?:edge transparency|matting))', 'soft edges and transparency'),
    (r'(?:(?:reusable |reuse (?:a )?)(?:video|moving) cutouts?|export (?:a )?transparent video|video mask timing|transparent png sequence)', 'reusing a moving cutout'),
    (r'(?:hybrid video (?:production|scenes?)|generated video backgrounds?|real (?:action|footage) (?:with|and) (?:a )?generated (?:background|scene)|first and last frame transitions?)', 'combining real action with a generated scene'),
    (r'(?:(?:adapt|adapting) (?:a )?(?:reel|video) template|retime replacement (?:footage|clips?)|(?:template|reel) replacement footage|reframe (?:a )?template clip)', 'adapting a template to replacement footage'),
    (r'(?:subject driven transitions?|environmental transitions?|doorway transitions?|(?:object|hand) wipes?|partial foreground cover)', 'transitions driven by the scene'),
    (r'(?:break(?:ing)? (?:photo|picture|video) frame|(?:hand|subject) (?:outside|crossing) (?:a )?(?:photo|picture) (?:border|frame)|(?:enter|entering) a (?:photo|photograph)|photo to video transition)', 'breaking the picture frame'),
    (r'(?:lost (?:object|video|motion) track|fix (?:a )?slipping mask|(?:video|object) tracking drift|recover (?:a )?lost track)', 'recovering a lost track'),
    (r'(?:reverse (?:a )?(?:camera (?:move|movement)|product reveal)|reversing (?:a )?camera move|work backwards from (?:a )?final frame|(?:end|finish) on (?:an )?(?:original|approved) (?:photo|image|still))', 'reversing a camera move'),
    (r'(?:(?:plan (?:a )?)?foreground (?:reveals?|transitions?)|reveal (?:a product )?(?:behind|through) (?:a |an )?(?:leaf|curtain|screen|door)|(?:camera (?:moves?|moving)|move camera) past (?:an? )?(?:object|post|pillar|curtain))', 'foreground reveals'),
    (r'(?:(?:realistic )?camera movement|(?:camera (?:movement|travel)|dolly) (?:vs|versus|and) zoom|camera parallax|camera (?:or|vs) object movement|moving camera (?:or|vs) moving object)', 'camera movement and depth'),
    (r'(?:(?:check )?product (?:continuity|consistency) in (?:an? )?(?:ai )?video|check product continuity|(?:keep product same|preserve product details) in (?:a )?video|verify (?:a )?product reveal)', 'product continuity through a reveal'),
    (r'(?:(?:choose|compare|pick) (?:an? )?(?:ai )?video models?|(?:ai )?video model (?:comparison|selection)|which (?:ai )?video model should i use)', 'comparing video models'),
    (r'(?:(?:finish|trim|retime) (?:an? )?(?:generated|ai) (?:shots?|footage|videos?)|generated video timing|(?:fix )?final hold in (?:a )?video)', 'finishing a generated shot'),
    (r'(?:generated (?:scene |video )?transitions?|editable video cutouts?|video cutout mask|transparent video subject)', 'generated transitions and editable cutouts'),
    (r'(?:foreground wipes?|whip pans?|(?:match|connect) (?:two |these )?shots|transitions between shots|before and after (?:reels?|transitions?))', 'choosing transitions between shots'),
    (r'(?:(?:reel|video|animation) (?:motion paths?|easing)|motion paths? and speed|smoother (?:reel|video) movement)', 'motion paths and speed'),
    (r'(?:retime (?:a )?(?:photo |video )?grid|grid (?:animation )?timing|stagger (?:photo|video) tiles)', 'grid timing after a layout change'),
    (r'(?:(?:choose|pick|find) music for (?:a )?(?:reel|video)|(?:reel|video) music (?:selection|library|export)|music missing from (?:video|reel) export)', 'choosing music for a video'),
    (r'(?:match cuts?|eye trace|[jl] cuts?|creator editing|text behind a moving subject|cut on action)', 'creator editing and visual storytelling'),
    (r'(?:solo filming|phone footage|found footage)', 'solo filming and found footage'),
    (r'(?:avatar video|voice over vlog|mix personal clips)', 'mix personal clips, voice-over and avatars'),
    (r'(?:(?:animated|reel|video|bilingual) captions|(?:moving|reel|video) overlays)', 'short-form overlays and animated captions'),
    (r'(?:(?:check|verify|review) (?:(?:exported |extracted |timed )captions|(?:exported |extracted |timed )?subtitles)|subtitle exports?|extracted captions)', 'checking extracted captions'),
    (r'(?:beat sync(?:ed)?(?: reels?| videos?)?|music sync(?:ed)?(?: reels?| videos?)?|(?:cut|sync|edit) (?:to )?(?:beat|music)|sync (?:clips?|reels?|cuts?|video) to (?:music|beat)|beat markers?)', 'beat timing and music-synced edits'),
    (r'(?:(?:reusable )?(?:reel|video) templates?|capcut style (?:reels?|templates?)|templated reels?)', 'reusable reel templates'),
    (r'(?:(?:moving|animated|video|reel) collages?|(?:layered|reel|video|capcut(?: style)?) transitions?|(?:photo|picture) grid (?:animation|reel)|(?:animated|moving) photo stacks?)', 'moving collages and layered transitions'),
    (r'(?:replace (?:a |one |linked )?(?:clip|shot|photo)s? in (?:a )?(?:reel|video) template|(?:linked|replaceable) (?:video|reel) (?:clips?|slots?))', 'replacing clips in a video template'),
    (r'(?:musical interpretation for (?:video|reels?|editing)|(?:land|time) (?:a )?reveal (?:on|to) (?:beat|music)|(?:animate|sync) (?:a )?(?:grid|panels|transitions) to (?:music|beat))', 'musical interpretation for moving pictures'),
    (r'(?:timeline review|review (?:a )?(?:video )?timeline|revise (?:a )?timeline|timeline revisions?)', 'timeline review and revisions'),
    (r'(?:editable (?:reels?|videos?|timelines?|video projects?)|video handover)', 'editable video handover'),
    (r'(?:reference video breakdown|(?:analyse|analyze|break down) (?:(?:a|this) )?(?:reference )?(?:video|reel)|shot breakdown)', 'reference video breakdown'),
    (r'(?:creative style discovery|(?:video|reel|graphic) styles?|visual style library)', 'creative style discovery'),
    (r'(?:openverse|media sourcing|stock (?:images?|audio|music)|media credits)', 'media sourcing and credits'),
    (r'(?:product demo video|website (?:demo|walkthrough)|film direction|software (?:demo|walkthrough))', 'film direction and product demonstrations'),
    (r'(?:creative specialists?|video specialists?|video editing tools?|concat video editor|rea video|shot maps?)', 'creative specialist selection'),
    (r'(?:ai video tools?|local video generation|open generative ai)', 'choosing ai video tools'),
    (r'(?:specialist (?:evaluation|status|maintenance))', 'specialist evaluation and maintenance'),

    (r'(?:video editing|edit(?:ing)? video)', 'video and motion production director'),
    (r'(?:(?:combine|mix) (?:photos|stills|photographs) and (?:video|footage)|plan (?:a )?(?:reel|video)|(?:video )?storyboards?)', 'production planning for mixed media'),
    (r'(?:(?:ai )?video (?:budget|credits|job recovery|generation costs?))', 'video service approvals and recovery'),
    (r'(?:show|browse|find|compare) (?:past|previous|old) (?:designs|posters|graphics|styles)', 'visual catalogue'),
    (r'(?:reusable|poster|graphic|design) templates?', 'creative references, templates'),
    (r'(?:install|installation|set up)(?: (?:super )?skills)?', 'for a first installation'),
    (r'(?:update|upgrade|roll ?back) (?:super )?skills', 'user-requested updates and rollback'),
    (r'(?:client contracts?|contract templates?)', 'commercial contract drafting'),
    (r'(?:reusable )?design systems?', 'visual preference discovery and design system'),
)


def related_phrase(query: str) -> str:
    words = ' '.join(WORD.findall(query.casefold()))
    words = re.sub(r'^(?:please |how (?:to |(?:do|can) i ))', '', words)
    words = re.sub(r'\b(?:me|my|our|the) ', '', words)
    return next((phrase for pattern, phrase in PHRASES if re.fullmatch(pattern, words)), '')


def load_sources(root: Path, scope: str) -> list[Path]:
    """Load approved sources only, not arbitrary filesystem paths or external code."""
    root = root.resolve()
    paths: list[Path] = []
    if scope in ('all', 'prompts'):
        manifest = root / 'references/routes.json'
        try:
            routes = json.loads(manifest.read_text(encoding='utf-8'))['prompts']
        except (OSError, ValueError, KeyError, TypeError) as exc:
            raise ValueError(f'Cannot read trusted routing manifest: {exc}') from exc
        if not isinstance(routes, list) or not routes:
            raise ValueError('Trusted routing manifest has no prompts')
        for route in routes:
            name = route.get('file') if isinstance(route, dict) else None
            if not isinstance(name, str):
                raise ValueError('Invalid prompt path in manifest')
            p = root / name
            if not name.startswith('prompts/') or p.suffix != '.md' or not p.resolve().is_relative_to(root / 'prompts'):
                raise ValueError('Untrusted prompt path in manifest')
            paths.append(p)
    if scope in ('all', 'references'):
        paths.extend(root / name for name in REFERENCE_FILES)
    missing = [p.relative_to(root).as_posix() for p in paths if not p.is_file()]
    if missing:
        raise ValueError('Missing approved source files: ' + ', '.join(missing[:5]))
    return sorted(set(paths))


def search(root: Path, query: str, scope: str = 'all', limit: int = 8) -> list[dict]:
    """Rank matching lines with transparent term and exact-phrase boosts."""
    terms = list(dict.fromkeys(w.casefold() for w in WORD.findall(query) if w.casefold() not in STOPWORDS))
    if not terms:
        return []
    phrase = ' '.join(query.casefold().split())
    related = related_phrase(query)
    ranked: list[dict] = []
    for path in load_sources(root, scope):
        lines = path.read_text(encoding='utf-8').splitlines()
        matches = []
        for idx, line in enumerate(lines, 1):
            lowered = line.casefold()
            words = set(WORD.findall(lowered))
            present = [term for term in terms if term in words]
            expanded = bool(related) and related in lowered
            if not present and phrase not in lowered and not expanded:
                continue
            score = 3 * len(present) + (7 if len(present) == len(terms) else 0)
            if expanded:
                # Outrank incidental matches, including exact text in examples.
                score += 21 + 3 * len(terms)
            if phrase in lowered:
                score += 12
            if line.lstrip().startswith('#'):
                score += 1
            matches.append((score, idx, line.strip()))
        for score, line_no, line in sorted(matches, key=lambda v: (-v[0], v[1]))[:2]:
            ranked.append({'path': path.relative_to(root).as_posix(), 'line': line_no,
                           'score': score, 'excerpt': line[:320]})
    return sorted(ranked, key=lambda x: (-x['score'], x['path'], x['line']))[:limit]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('query', nargs='+', help='Ordinary search terms; quote multiword phrases')
    parser.add_argument('--scope', choices=('all', 'prompts', 'references'), default='all')
    parser.add_argument('--limit', type=int, default=8, help='Maximum matches, 1 to 20')
    parser.add_argument('--json', action='store_true', help='Emit bounded JSON results')
    args = parser.parse_args()
    if not 1 <= args.limit <= 20:
        parser.error('--limit must be between 1 and 20')
    root = Path(__file__).resolve().parent.parent
    try:
        results = search(root, ' '.join(args.query), args.scope, args.limit)
    except (ValueError, OSError) as exc:
        parser.exit(2, f'Guidance lookup unavailable: {exc}\n')
    if args.json:
        print(json.dumps({'query': ' '.join(args.query), 'matches': results}, ensure_ascii=False))
    elif not results:
        print('No indexed line matches. Use the complete selected master prompt and relevant official documentation.')
    else:
        for r in results:
            print(f"{r['path']}:{r['line']} [score {r['score']}]\n  {r['excerpt']}")
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
