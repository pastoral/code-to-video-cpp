"""Write docs/STYLES.md: every style grouped by the story it suits best.

Run from the skill folder: python scripts/make_styles_list.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STORY = {  # code: heading, what kind of story, first picks
    'H': ('History and ancient worlds', 'Empires, old battles, lost cities, period drama, famous last days.', [333, 389, 17, 153]),
    'D': ('Disaster and survival', 'Shipwrecks, storms, collapses, war, rescues, people against nature.', [354, 156, 471, 574]),
    'M': ('Mystery, crime and suspense', 'Heists, spies, unsolved cases, secrets, a twist at the end.', [250, 355, 503, 340]),
    'X': ('Horror and ghost stories', 'Hauntings, curses, dark legends, things in the water.', [439, 532, 36, 77]),
    'S': ('Science explainers', 'Light, sound, forces, the very small, how we found out.', [84, 91, 259, 69]),
    'E': ('Engineering and how things work', 'Machines, buildings, bridges, cutaways, why it failed.', [526, 527, 224, 231]),
    'T': ('Technology and the future', 'AI, hacking, space, robots, games, retro computing.', [510, 341, 552, 512]),
    'N': ('Nature and animals', 'Wildlife, oceans, plants, landscapes, strange creatures.', [408, 615, 13, 541]),
    'A': ('Action, sport and chases', 'Races, fights, stunts, records, last-second wins.', [529, 348, 290, 496]),
    'C': ('Comedy and cartoons', 'Absurd true facts, talking animals, children, slapstick.', [370, 433, 519, 501]),
    'R': ('Love, family and feelings', 'Romance, childhood, memory, loss, quiet human moments.', [489, 278, 573, 257]),
    'F': ('Myth, folk tale and fantasy', 'Legends, fairy tales, gods, magic, bedtime stories.', [300, 473, 115, 440]),
    'P': ('Art, artists and biography', 'Lives of artists, portraits, movements, one person\'s story.', [249, 263, 361, 113]),
    'L': ('Food, craft and everyday life', 'Recipes, makers, markets, traditions, small daily wonders.', [4, 421, 223, 435]),
    'B': ('Business, brands and products', 'Company stories, launches, fashion, luxury, adverts.', [506, 613, 537, 616]),
    'G': ('Data, maps and news', 'Numbers, rankings, routes, history on a map, quick explainers.', [564, 624, 619, 134]),
    'U': ('Dreams, mind and big ideas', 'Psychology, philosophy, paradoxes, memory, the surreal.', [375, 360, 463, 325]),
}
DEFAULT = dict(Architecture='E', Atmosphere='D', Cinematography='M', Graphics='G', Materials='L', Nature='N', Optics='S', Painting='P',
               Paper='F', Print='P', Puppetry='C', Science='S', Sculpture='P', Surrealism='U', Textile='L')
# Chosen by hand where the family default is not the best match.
PICKS = {
    'H': '20 23 38 176 344 599 264 15 30 61 97 304 342 474 151 333 389 494 610 65 127 298 17 18 26 67 87 153 319 379 571 182',
    'D': '187 11 292 567 569 574 5 62 170 198 212 219 471 243 244 313 328 357 387 443 460 100 107 74 109 214 354 550 44 140 217 105 497 48 258 562',
    'M': '190 383 189 200 54 288 484 208 340 228 291 83 40 154 483 388 509',
    'X': '439 464 66 77 173 303 457 36 532 47 402',
    'S': '119 78 266 296 203',
    'E': '224 231 399 525 7 229 273 306 371 446 466 526 52 112 238 245 252 322 336 448 455 237',
    'T': '341 555 6 71 510 530 533 534 536 552 553 563 295 393 400 476 551 605 512 513 75 500',
    'N': '142 213 324 285 338 570 581 615 16 46 53 86 98 299 310 317 345 352 380 427 76 593 608 511 516 541 576 55 367 545 199 297',
    'A': '477 58 362 34 72 80 89 122 194 201 215 290 348 385 425 584 102 136 197 260 372 386 529 560 222 110 180 376 429 81 116 144 382 155 242 496 143 157 111 327',
    'C': '32 392 395 430 451 458 461 465 498 124 96 334 482 501 547 549 88 92 95 218 234 535 591 592 602 138 146 148 320 627 518 520 601 271 308 318 381 447 468 488 64 137 248 475 519 152 426 131 594 160 195 227 363 502 546 178 125 419',
    'R': '596 163 257 278 432 495 568 573 575 582 589 558 261 499 73 82 450 486 505 585 347 489 543 453 417 29 188 416 490 192 283 444 479 251',
    'F': '335 337 177 369 548 587 531 607 9 42 90 94 115 186 410 473 480 487 579 606 305 326 174 50 202 440 578 609 27 145 312',
    'P': '120 169 504 621 113',
    'L': '356 597 588 612 85 162 428 104 166 185 604 286 284 139 209 225 4',
    'B': '351 491 600 506 507 508 590 611 613 614 618 622 106 211 456 517 522 523 537 539 540 556 598 616 617 625 626 630 309 323 365 407 528 272 63 253 267 302 330 414 524 538 586 559 620 141 623 274 316 603 183 206 220 467 204',
    'G': '406 449 470 557 565',
    'U': '210 332 339 346 472 101 149 359 481 572 33 239 463 2 171 254 311 409 130 431 438 445 452 459 515 368 580 126 554 41',
}
TONE = dict(Playful='Light and fun', Mischievous='Cheeky, with a wink', Kinetic='Fast and energetic', Elegant='Polished and calm', Awe='Big and epic',
            Tense='Tense, high stakes', Tender='Warm and emotional', Dreamlike='Dreamy', Quiet='Slow and thoughtful', Eerie='Dark and unsettling')

looks = {d['number']: d for d in (json.loads(p.read_text(encoding='utf-8')) for p in (ROOT / 'library/recipes').glob('*.json'))}
story = {}
for code, ids in PICKS.items():
    for n in map(int, ids.split()):
        assert n in looks and n not in story, f'{n} listed twice or unknown'
        story[n] = code
for n, d in looks.items():
    story.setdefault(n, DEFAULT[d['recipe']['family']])
for code, v in STORY.items():
    for n in v[2]:
        assert story[n] == code, f'first pick {n} is not in {code}'
cell = lambda s: ' '.join(s.split()).replace('|', '/')
slug = lambda s: s.lower().replace(',', '').replace("'", '').replace(' ', '-')
out = [f'# All {len(looks)} styles, matched to stories', '',
       'Find your kind of story, then pick a style by what you see and by its tone. Each style is listed once, under its best match. It can suit other stories too. Click a number to see a picture.', '',
       'The matches are suggestions, based on each style\'s subject, material and mood. Test one shot before you commit to a whole film.', '',
       'To use a style, tell Claude its number: *"Use style 408 for this shot."* To read its recipe, run `python3 scripts/styles.py show 408`.', '',
       '## Quick guide', '', '| Your story | Good for | Try first | Styles |', '|---|---|---|---|']
for code, (head, about, first) in STORY.items():
    picks = ', '.join(f"{looks[n]['style']} ({n})" for n in first)
    out.append(f'| [{head}](#{slug(head)}) | {about} | {cell(picks)} | {sum(c == code for c in story.values())} |')
for code, (head, about, _) in STORY.items():
    out += ['', f'## {head}', '', about, '', '| No. | Style | What you see | Tone |', '|---|---|---|---|']
    out += [f"| [{n}](../library/stills/{n}.webp) | {cell(looks[n]['style'])} | {cell(looks[n]['description'])} | {TONE[looks[n]['recipe']['mood']]} |" for n in sorted(looks) if story[n] == code]
(ROOT / 'docs/STYLES.md').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
print(len(looks), 'styles;', {STORY[c][0]: sum(x == c for x in story.values()) for c in STORY})
