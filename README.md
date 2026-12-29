# humoyun-site

My personal website and resumes: [humoyunxujaev.github.io](https://humoyunxujaev.github.io)

It's a small static site in English, Russian and Uzbek. Every page is plain HTML with no framework and no tracking, so it loads almost instantly and prints cleanly to PDF. The idea comes from [motherfuckingwebsite.com](https://motherfuckingwebsite.com) and its follow-ups.

## What's inside

| Page | What it shows |
|---|---|
| Home | Short intro, contacts, resumes, highlights, principles, tech stack |
| Projects | Every project I've worked on, with role, stack and results |
| About | Who I am outside of work: languages, sport, interests, photos |
| Resumes | Six versions: general, backend, Go, Python, frontend, mobile |

Each page exists in three languages: English at the root, Russian in `/ru/` and Uzbek in `/uz/`.

## How it works

All the text lives in one file, `content.py`. The script `build.py` reads it and writes the finished pages into `site/`.

```
content.py    all text: projects, resumes, about page, contacts
build.py      turns content.py into HTML
assets/       site icon and the picture shown when a link is shared
photos/       pictures for the About page
site/         the generated website (not committed)
```

Run it locally with Python 3:

```bash
python3 build.py
```

Then open `site/index.html` in a browser. Pillow is optional; with it installed, photos are resized and compressed during the build.

## Editing

**Change any text.** Edit `content.py` and rebuild. Each string has an English, Russian and Uzbek version, written as `T("English", "Русский", "Oʻzbekcha")`.

**Add a project.** Write its bullet points in the `B` dictionary, then add an entry to `PROJECTS`. The counter and the 1 / N indicator update by themselves. To show it in a resume, add it to the matching block in `VARIANTS`.

**Make a resume for a specific job.** Copy a block in `VARIANTS`, give it a new `slug`, and reorder or swap the bullet IDs. Each achievement is written once and reused, so nothing gets out of sync.

**Change search titles and descriptions.** Edit `SEO` in `content.py`.

**Add photos.** Put images into `photos/`. A file named `me.jpg` becomes the portrait; the rest appear on the About page in file-name order. Captions are optional and go in `CAPTIONS`.

**Save a resume as PDF.** Open any resume page and press Ctrl+P (Cmd+P on Mac), then choose Save as PDF. Navigation is hidden in print.

## Deployment

Every push to `main` builds the site and publishes it to GitHub Pages through `.github/workflows/deploy.yml`. In the repository settings, Pages should use **GitHub Actions** as its source.

If I move to my own domain, I only need to change `SITE_URL` in `content.py`. Links, the sitemap and search engine tags follow it automatically.

## Contact

Humoyun Hujaev, software engineer in Tashkent

hujaevhumoyun01@gmail.com · [LinkedIn](https://www.linkedin.com/in/humoyun-hujaev/) · [GitHub](https://github.com/HumoyunXujaev)

Need a project built? My team takes outside work at [Capibara Solutions](https://capibara-solutions.tech).