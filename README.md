# Marketing

**Your AI agent writes ads, social posts and emails for one business in
chat.** The agent learns your brand, studies your market and sends you each
piece to approve.

[![Deploy on Task & Tool](https://taskandtool.com/images/deploy-button.svg)](https://taskandtool.com/accounts/register?starter_app=marketing)

![Bellwork Boxing's Instagram slideshow, its TikTok and its First class $0 ad](https://taskandtool.com/images/starter-apps/marketing.webp)

It's made to run on Task & Tool. Each app there has its own computer for
your AI agent. The agent uses the skills and scripts in this repo to
research competitors, write ads, posts and emails, make their pictures and
review each piece before you see it. The work is plain text files. You can
browse all of it as a website built with Quartz.

## Get started

Click the button above, or pick Marketing when you create an app on [Task &
Tool](https://taskandtool.com/starter-apps/marketing). Then ask the agent to
learn your brand from your website. If you have no site, tell it about the
business in the chat.

See it in use on the [Marketing
page](https://taskandtool.com/starter-apps/marketing).

## Features

### Start from your site, your photos or a chat

The agent reads your website and your Google listing. It writes notes on
your voice, colors, audience, services, prices and reviews. You can send
photos in the chat for the agent to use. Every fact the agent uses comes
from those notes. When a fact is missing, the agent asks you for it.

### Research on your competitors' ads and reviews

You and the agent agree on three to five competitors. With a ScrapeCreators
connection, it reads their posts and the ads they run in the Meta, Google
and LinkedIn ad libraries. With Apify it also reads Google Maps reviews,
Reddit and forum threads, and the TikTok Creative Center's top ads for your
industry. With DataForSEO it finds what people search for and how many
search each month.

Meta's ad library has the start date of each active ad. The agent notes
which ones a competitor has kept running past 30 or 90 days. It writes a
one-page brief: the angles competitors repeat, your customers' own phrases
and objections, and five to eight ideas. The agent ranks the ideas by their
evidence and how easy they are to make. It also finds ten threads where
people ask about what you sell. It drafts replies in your voice. You post
the replies.

### Ads sized for each platform

Ask for ads and the agent makes a set, each with its own idea and its own
look, from your notes and your photos. It writes the words that go beside
each one and sizes the pictures for the platform.

<p>
  <img src="https://taskandtool.com/images/marketing/bellwork-boxing-ad-free.webp" width="240" alt="Bellwork Boxing's Facebook ad: First class $0">
  <img src="https://taskandtool.com/images/marketing/bellwork-boxing-ad-review.webp" width="240" alt="Bellwork Boxing's review ad: 4.9 from 380 Google reviews">
</p>

### A week of posts from one idea

The agent writes posts for Instagram, Facebook, LinkedIn, TikTok, Google
Business Profile, Pinterest and X. It rewrites the post for each platform.
It makes TikTok slideshows and Instagram and LinkedIn carousels. Once you
approve a post, the agent schedules it through Zernio or Hootsuite if you've
connected one. Otherwise you post it.

<p>
  <img src="https://taskandtool.com/images/marketing/bellwork-boxing-instagram-renata.webp" width="240" alt="An Instagram post of Renata Alvarez's Google review">
  <img src="https://taskandtool.com/images/marketing/bellwork-boxing-tiktok-first-class.webp" width="240" alt="A TikTok on what to wear to your first boxing class">
</p>

### Email drafts in Gmail or Klaviyo

The agent puts newsletters into Klaviyo as campaigns. It sets up follow-ups
after a signup, booking or quote as Klaviyo flows. For a note to a few
customers, it writes one Gmail draft per customer. You send them. For a
business that sells to other businesses, the agent can also build a verified
list and write a cold email sequence of two or three emails.

### Pictures

The agent starts from your own photo when one fits. Otherwise it makes a
picture from scratch or builds one as a graphic.

### A review before you see anything

Before you see an ad or a post, the agent reviews it once: is it clear, is
it good for its platform, can every word be read on a phone, is every
fact in your notes, and does anything look or sound machine-made. It
fixes what it finds.

### A record of what worked

Ask how your ads and posts did. The agent reads the numbers from your own
accounts through a connection, or from an export you send, and keeps them
in `results.md`. It never estimates a number. You can have it do this on a
schedule.

### Browse the work as a website

The viewer is a Quartz site of the app's notes. It has search, a folder
explorer, backlinks and a graph. Open an ad or post and you see the piece:
its copy, pictures and clips beside its platform. A brand
color written as a hex code has a swatch next to it.

### Skills in this repo

The agent loads a skill, a file of instructions, when it needs one. There
are 9 here:

| Skill | What it's for |
|---|---|
| `brand` | Gathering facts, photos and the brand's look |
| `research` | Competitors' ads and posts, customers' words, threads worth a reply |
| `writing` | Writing in the owner's voice and editing the draft |
| `ads` | Ads: each ad's picture and the words beside it |
| `social-post` | Organic posts in your voice, each with its picture |
| `email` | Newsletters and follow-ups as drafts |
| `cold-email` | Lists, verification, sequences and replies |
| `growth-plan` | Which two or three strategies to run for months |
| `tropes` | Spotting copy and pictures that look machine-made, and the review |

### Prompts and scripts on a schedule

Ask the agent to schedule a job. A job can be a prompt the agent answers in
a new chat. It can also be a command the agent runs. For example:

| Job | Prompt |
|---|---|
| Monthly numbers | "Record how my ads did and tell me what to make next" |
| This week's posts | "Write this week's social posts and show them to me" |

The agent leaves a scheduled job's work as a draft or a paused ad unless
you've told it to post, send or spend.

## Why run it on Task & Tool

Task & Tool is the easiest place to run it. The agent asks you for a
connection when it needs one. You approve the work in the chat. Each app
has:

- Its own computer for the agent
- A dev address where your team browses the work
- Publishing on your own domain with a free SSL certificate. Only your team
  sees production until you make it public. If you make it public, anyone
  can see all of it. That includes research and raw material.
- Connections to Meta, Google, Klaviyo, ScrapeCreators, Apify and any
  service with an API. We hold their keys.
- Scheduled jobs for the numbers and posts above
- Sign-in for your team on the viewer

## Make it your own

Ask the agent for any change in the chat. To start from your own copy, fork
this repo, change what you like, and start a new app from your fork on Task
& Tool. You can also copy its skills from `.claude/skills/` into another
repo.

## What's in the repo

```
brand/  public/   notes on the brand and the business's published facts
media/            your photos and clips
research/         competitors, customers' words, threads and the brief
creatives/        one ad or post per folder: creative.md, pictures, clips
emails/           one email or sequence per folder
results.md        what ran and what it did, newest first
plan.md           the strategies chosen, and why
lists/            the people a strategy reaches
raw/              material as it arrived: crawls, downloads, notes
scripts/          the viewer and its tests
viewer/           the viewer's settings and its three plugins
.claude/skills/   the 9 skills
AGENTS.md         what the agent reads first
.taskandtool/     setup for an install on Task & Tool
starter-app.json  what the app needs and its chat suggestions
```

## Commands

The agent runs these on the app's computer.

- `npm run dev`: serve the viewer on port 3000 and see each edit on refresh.
  Quartz is installed on the first start. To run it on your own computer,
  you need Node 22 or later, Python 3 and git.
- `npm run build`: build the viewer as a static site in `dist/`.
- `npm run deploy`: build the viewer and publish it to production. Task &
  Tool only.
- `python3 scripts/test_viewer.py`: test the viewer.

## Third-party tools

- [Quartz](https://quartz.jzhao.xyz) v5.0.0 (MIT) for the viewer. Its
  plugins are pinned in `viewer/quartz.lock.json`.
- [`tt-crawl`](https://github.com/taskandtool/crawler), our crawler, for
  reading sites and Google listings.
- `requests` (Apache-2.0), for the Python scripts.

## Contributing

Pull requests are welcome. The repo has no credentials. We scan for secrets
before each push.

## License

MIT. See `LICENSE`.
