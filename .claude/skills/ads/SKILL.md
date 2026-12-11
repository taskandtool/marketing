---
name: ads
description: "Makes paid ads for the business: each ad's picture and the words beside it. Use for \"a Facebook ad\", \"create ads\", \"a set to test\", \"new creatives\", ad ideas or angles, and follow-ups like \"three more\" or \"make the headline bigger\". Not for organic posts (social-post)."
---

# Ads

Think outside the box and make scroll-stopping ads: eye-catching pictures, compelling hooks, less text and more imagery. Be bold in what the ad shows and plain in what it says.

## 1. Research

Read the notes in `public/` and `brand/` and find what sells this business: the offer, any USP, benefits and features, trust signals and social proof (reviews, numbers, the owner or team). Look at the photos in `brand/images.md`. Note the brand's colours and fonts. Facts, numbers and reviews come only from the notes. Read `research/brief.md` when there is one. Look at the ads already in `creatives/` and repeat none of their ideas.

## 2. Hooks

Every ad needs a good hook: one a stranger gets at once, compelling and above all clear.

- **Say something specific.** What the reader gets, what the business will do for them, the offer, a number, a customer's words. A headline that could sit on any business's ad is not a hook.
- **Plain beats clever.** No puns, no pair of clipped fragments, and questions only rarely.
- **Every ad carries the offer.** Use the real offer from the notes. Never invent an offer, a discount or a guarantee.
- **Every ad its own idea.** Each has its own kind of hook, its own look, and a headline built differently from the others. A set is not one ad per service.

Show more than tell: the picture is the hook as often as the words are. Look for the picture nobody expects in a feed. Use the business's own photos where they are striking, and generate a picture when the idea needs one no photo of theirs can show:

```bash
python3 ~/tools/taskandtool.py make-image --prompt "<the scene, as you would brief a photographer>" --out creatives/<folder>/picture.jpg --size 4:5
```

Mix the two across a set. Never pass a generated picture off as the business's work.

## 3. Design

Build each ad as its own HTML file at the exact size, written from an empty file: feed 1080x1350, story 1080x1920, square 1080x1080, Google's wide 1200x628.

- **Phone first.** Headlines and numbers 50px or more at 1080 wide; nothing under 26px, the offer included.
- **Less is more.** The hook, the offer and a call to action. Every extra word is cut: no label naming the service, no line explaining another, no caption, no paragraphs, no small print. The business's name never appears as a small line of text. No phone number or web address on the picture: the platform's own button takes the reader there.
- **Let the picture carry it.** Give it most of the space and don't clutter it. Avoid banners or strips across the bottom.
- **A strong order.** One thing dominates, one thing sells, one thing asks for the action.
- **Nothing wraps or clips** by accident.

## 4. Render and look

```bash
~/.local/bin/chrome-headless-shell --no-sandbox --hide-scrollbars \
  --window-size=1080,1350 --screenshot=creatives/<folder>/feed.png creatives/<folder>/feed.html
```

Open each picture and look at it, full size and as small as a phone shows it. Fix what is wrong and render again.

## 5. The words beside each ad

The text the platform shows beside the picture: the hook, the selling points, the offer and how to reach the business. Plain words, as the owner would say them. Line breaks, ✅ and emoji are welcome where they help. No two open the same way.

## 6. Show

Each ad is a folder `creatives/YYYY-MM-DD-<slug>/` with its picture, its HTML and `creative.md`: frontmatter `kind: ad`, `platform`, `files`, `copy.primary_text`, `copy.headline` and `copy.cta` (the button's words), then its hook in a line. Show the set to the owner as the feed will show it:

```bash
python3 .claude/skills/social-post/social_mockup.py <folder> [<folder> …] --send "<one line for the owner>"
```

In your reply, tell the owner which offers would make the ads stronger when the notes hold only a weak one.
