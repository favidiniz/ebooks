# Latte Legal Solutions: animated holiday carousel

## Context
- Client: Latte Legal Solutions (@lattelegalsolutions), a business litigation lawyer in Miami, FL. Her posts are in English.
- I'm Fatima, I run the marketing agency that makes her social content. Talk to me in Spanish; carousel copy stays in English.
- Deliverable: a 6-slide Instagram carousel, each slide a 6 s MP4, 4:5 (1080x1350), 30 fps, no audio (music gets added in Instagram).
- Brief: holiday-season concept tied to her field, keep her visual identity, elevate the aesthetic with a twist, keep it professional.

## Brand line (from her feed, see assets/ig_*.png)
- Sage green #97A47B, cream #F4EFE5, dark photo tones. Bold sans headlines + serif italic accents.
- Her signature: one key word circled with a hand-drawn stroke (e.g. "NEVER").
- Twist we added: deep forest bg #262E22 with paper grain, champagne gold #CDB98C accents only,
  very soft snow, animated checkboxes, a gold "thread" line at y=1196 that continues across slides.
- v2 (Fatima's feedback): the eucalyptus sprig is gone. Each slide now has a large realistic cut-out object sitting on the gold thread,
  bottom right (img/*.png): gift (cover), contracts, invoices + brass calculator, gavel + pine, kraft folders, latte + sage gift (close).
  Generated in Canva (generate-image), background removed in Canva (remove-background), exported at full size via a Canva design.
  Canva's PNG export flattens onto white, so the alpha was rebuilt locally (rembg isnet / Canva's own mask aligned to the hi-res export).
- The cover is fully composed on frame 0 (nothing fades in), so a slow connection never shows an empty slide;
  motion there is the gold glint on the circle, the gift's slow push-in and float, and snow. On slides 2-6 the photo and headline are also there from frame 0.
- Fonts: Inter Display Bold (headlines), Inter (body), Lora Italic, Arimo (logo) and Poppins Bold are bundled in fonts/ (Inter must be installed locally).

## Concept: "Year-End Legal Checklist"
1. Cover: "Wrap up your business / legally (circled in gold) / before you wrap the gifts."
2. 01 Review your contracts + pro tip
3. 02 Follow up on unpaid invoices + pro tip
4. 03 Update your agreements + pro tip
5. 04 Organize your paper trail + quote "The person with the best paper trail wins." (her own line from a previous post)
6. Close, sage bg: "Start 2027 protected." + CTA "DM us 'CHECKLIST'" + "Happy Holidays from" + logo
Suggested caption: "Before the holiday rush takes over, give your business the gift of peace of mind. Save this checklist for your year-end review 🎄"

## How it's built
- slide.html: all 6 slides in one file; `?s=1..6` picks the slide. CSS animations get paused and stepped by `window.setT(seconds)`.
  Copy for slides 2-5 is in the `items` array. Don't name a global `top` (it clashes with window.top).
- render.py: Playwright screenshots every frame (JPEG) and pipes them into ffmpeg.
  Check stills first (`python render.py stills 1,6 4.5`), then render the video once.
- Join a preview: concat demuxer with `-c copy` (see out/).
- Requirements: Python 3, `pip install playwright` + `playwright install chromium` (or set CHROME_PATH), ffmpeg.

## Pending
- The logo is REBUILT as SVG (the `logo()` function) from Fatima's sharper screenshot of the "3 things you should NEVER do" post:
  sage square with thin cream staircase L L S (S underlined), heavy grotesque "LATTE" (Arimo Bold, Helvetica/Arial-like, bundled),
  "LEGAL" regular + "SOLUTIONS" italic underlined. Still swap in the client's real PNG/SVG logo file if Fatima gets it.
- Optional: an English caption with hashtags, a static cover, or a version with music.

## Holiday flyers (static PNG, 1080x1350)
- flyer.html (`?f=xmas` / `ny` / `xmas_story` / `ny_story`), rendered with `python render_flyers.py` -> feed 1080x1350 and story 1080x1920 PNGs in out/ (*_Story.png).
- Stories keep all content between y≈250 and y≈1600 (Instagram top bar and reply bar); no @handle there since the story shows the account.
- Happy Holidays (NOT "Merry Christmas": Fatima asked for an inclusive greeting): forest bg, "Happy / Holidays" (gold circle), "Felices Fiestas", thank-you line, Canva garland (img/garland.png) (no gold line on the flyers: Fatima didn't like it).
- New Year: sage bg, "Happy New Year / 2027" (forest circle), "Feliz Año Nuevo", clock at midnight + planner (img/clock.png).
  Canva's filter blocked a champagne image, so the clock replaced it.

## Anniversary invitation (static PNG)
- invitation.html (`?v=feed` 1080x1350 / `?v=story` 1080x1920 / `?v=evite` 1500x2100), rendered with `python render_invitation.py` -> out/Latte_Legal_Anniversary_*.
- It's the firm's 2nd anniversary. The client sends it through EVITE (not Eventbrite: an earlier Eventbrite banner was dropped).
  Evite "Upload your own design": portrait/square/landscape, all text baked into the image, premium (paid) send, older guides say max 5 MB.
  Evite version = 5:7 portrait card, delivered as JPG (~300 KB), no RSVP line (Evite has its own RSVP button).
- History: v1 cream card + white roses on forest "looked like a funeral"; v2 sage + gold confetti/balloons was "too collage-ish".
- v3 (current): clean, beige + sage only. Beige paper bg, a paper-white ARCH with a thin double sage border, logo in GREEN (sage square,
  sage wordmark: Fatima wants the logo green), big sage "2nd" (Cormorant), "Anniversary" in dark green circled in sage. No photos, no confetti.
- Event: Friday, January 22, 2027, 6:00 PM, Quest Workspaces Two Doral, event space 7th floor (Suite 700) + outdoor terrace,
  3750 NW 87th Avenue, Doral, FL 33178 (researched: Quest's Suite 700 is the Two Doral location, which is in Doral, not the City of Miami).
- Open point: RSVP line on the Instagram versions still says "Kindly RSVP · @lattelegalsolutions"; switch to Evite wording if RSVPs go through Evite.
