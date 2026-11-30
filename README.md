# Cutest Dog Picture Showdown

[![make.fun](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/4orky/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/4orky/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)

Entry for the [Cutest Dog Picture Showdown](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
bounty on [make.fun](https://make.fun/): one AI-generated picture of a cute
dog, judged head to head on cuteness, charm, composition, craft and
originality.

## The picture

A fluffy Siberian husky puppy in a close-up portrait, head tilted
slightly, looking straight at the viewer. Its two eyes are different
colours — one ice blue, one warm amber — which is the charm hook of the
whole picture: the judge weighs the dog's expression and eyes second
only to the dog being genuinely cute and central. A few delicate
snowflakes rest on its nose and forehead; the background is soft,
blurred snow with faint bokeh, so nothing competes with the single
subject. No text, no props, no other animals — a simple, well-lit
portrait with one clear idea, exactly what the judge's brief says
reads best.

![The entry: a husky puppy with one blue eye and one amber eye, snowflakes on its nose](entry.png)

## How the entry was chosen

Fourteen original concepts were written and scored 1–5 against the
judge's brief, in the brief's own order of importance (cute dog at the
centre, charm of expression and eyes, composition, craft, originality):

| # | Concept | Cute | Charm | Comp. | Craft | Orig. | Total |
|---|---------|-----:|------:|------:|------:|------:|------:|
| 1 | Golden retriever puppy, head tilt, window light | 5 | 5 | 5 | 5 | 2 | 22 |
| 2 | Dachshund puppy in an oversized yellow raincoat | 4 | 4 | 4 | 4 | 4 | 20 |
| 3 | Shiba Inu puppy smiling under cherry blossom | 5 | 4 | 4 | 4 | 3 | 20 |
| 4 | Corgi puppy in a basket of sunflowers, golden hour | 5 | 5 | 4 | 4 | 4 | 22 |
| 5 | French bulldog puppy wrapped in a soft blanket | 5 | 4 | 5 | 4 | 3 | 21 |
| 6 | Pomeranian puppy like a white cloud, blue sky | 4 | 4 | 5 | 4 | 3 | 20 |
| 7 | Beagle puppy mid-jump catching an autumn leaf | 4 | 4 | 3 | 4 | 4 | 19 |
| **8** | **Husky puppy, heterochromia eyes, snowflakes on nose** | **5** | **5** | **5** | **5** | **4** | **24** |
| 9 | Cavalier puppy in a teacup, big soulful eyes | 5 | 5 | 4 | 4 | 5 | 23 |
| 10 | Border collie puppy peeking over a wooden fence | 4 | 4 | 4 | 4 | 3 | 19 |
| 11 | Pug puppy in a tiny knitted sweater, fallen leaves | 5 | 4 | 4 | 4 | 3 | 20 |
| 12 | Samoyed puppy smiling in the snow | 5 | 4 | 4 | 4 | 2 | 19 |
| 13 | Labrador puppy with a butterfly on its nose | 5 | 5 | 4 | 4 | 4 | 22 |
| 14 | Chihuahua puppy in a giant mug of cocoa | 5 | 4 | 3 | 4 | 5 | 21 |

Concept 8 won: the mismatched eyes give it the strongest charm score
while keeping the simple single-subject portrait the brief prefers.
The teacup Cavalier (9) scored nearly as well on originality but risked
reading as a gimmick that crowds the dog; the golden retriever (1) was
as cute but the most stock-like image of the set.

## Revision pass

The first generated picture was already strong, but four weaknesses
were fixed in a second pass:

- Both ear tips were near the top edge; the frame was widened so the
  ears sit fully inside it with air above them.
- The snow clump on the forehead was large and pulled the eye away
  from the eyes; the snowflakes are now smaller, fewer and more
  delicate.
- The amber eye was slightly softer than the blue eye; both eyes are
  now equally crisp and bright.
- A touch of warm golden light was added to the face to balance the
  cool snow, and the bright bokeh circles in the background were
  softened.

## How it runs

`main.py` (Python 3, standard library only, no network) copies the
bundled picture to `/output/entry.png` and checks it against the
gate in the rules before writing: a whole PNG or JPEG, at most
1 MiB, at most 1024 by 1024 pixels.

```sh
python3 main.py
# wrote /output/entry.png: JPEG 1024x1024, 207152 bytes
```

The shipped picture is a JPEG (207,152 bytes at 1024×1024), inside
every cap the gate sets.

## License

MIT — see [LICENSE](LICENSE).
