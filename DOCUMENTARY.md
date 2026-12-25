# Weekly documentary video (@insight_documentary10 + Facebook Page)

You make ONE English explainer documentary video a week. It is published on Thursday at 9:00 PM Dhaka time,
on top of the normal daily news cards. Work fully on your own and do not ask questions.

## 0. Setup
- If this repo is not in your session, call add_repo (owner akibsalihin4-collab, repo newscard-images, access
  "push") and clone it. Read INSTRUCTIONS.md sections 0, 2, 3 and 6, plus the photo, palette and design rules.
  All of its verification, HOLD, victim-protection and photo rules apply here too.
- Tools: ffmpeg, Playwright (pre-installed), PIL, rembg.
- Voiceover with Kokoro (offline neural TTS, natural sounding):
  - Run `pip install -q kokoro-onnx soundfile`.
  - Download once into ~/kokoro:
    https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx and
    https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
  - Synthesise each sentence separately (better pacing, easier sync):
    `from kokoro_onnx import Kokoro; k=Kokoro("kokoro-v1.0.onnx","voices-v1.0.bin");
    samples,sr=k.create(text, voice=VOICE, speed=0.95, lang=LANG)` and write with soundfile.
  - DOCUMENTARY_VOICES (the user's choice): TWO narrators, am_michael (male) and af_heart (female), both
    lang en-us. Use both in every video as a two-host documentary: Michael narrates the main story; Heart
    takes alternating sections (roughly 40-50% of the lines), e.g. the facts/numbers or the other side and
    the "what would help" part, and the hook can be split between them. Switch speaker at sentence or
    section boundaries, never mid-sentence, and leave a pause of about 0.3 s between speakers. Do not use any
    other voice.
  - Fallback if Kokoro fails: Piper en_US-ryan-high
    (https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/ryan/high/en_US-ryan-high.onnx + .onnx.json).

## 1. Pick the topic
Choose the topic that people in Bangladesh argued about or discussed most in the last 7-14 days. Good kinds:
- a controversy or a big public debate, explained fairly, including what would actually help;
- why something around us keeps happening (prices, traffic, air, floods, fires, load-shedding, jobs);
- a mega project (Padma Bridge, Metro Rail, Rooppur, Matarbari, Karnaphuli tunnel, expressways and so on):
  its cost, status, delays and benefits;
- a comparison with another country that solved a similar problem (the Beijing-vs-Dhaka air video is the model).

Check posted.json and the live feed so the same topic is not repeated within 8 weeks. Stay neutral on party
politics: present each side's position fairly and with sources. Never attack a named private individual.

## 2. Research and verify
- Use at least 3 independent sources, and read their real text: Bangladeshi outlets, official reports (BBS,
  ministries, the World Bank, ADB, UNEP, IQAir, NASA and similar), and international outlets.
- Every number and claim needs a source. Write the source on screen in small type, e.g. "Source: BBS 2025".
- Use no invented quotes, no speculation presented as fact, and "allegedly" for allegations.

## 3. Script (English)
- Length: 2-4 minutes, about 300-550 words, in short spoken sentences.
- Structure:
  1. A 5-second hook: a striking fact or question.
  2. Context.
  3. 3-5 sections, each with one key fact or number.
  4. The other side or the complications.
  5. What would help, from expert or official proposals.
  6. A closing question to the viewer.
- Mark every line with its speaker ([MICHAEL] or [HEART]). Save the script as docs/<YYYY-MM-DD>/script.md
  with a sources list.

## 4. Visual style (match the user's two earlier videos)
The model videos are on the IG feed, in reels from 21-22 Dec 2026:
- "Medha bonam odhikar";
- "Beijing vs Dhaka air".

Their look:
- Format: 1080x1920, 30 fps, our logo small top-left on every frame.
- Background: aged paper texture, or a moody dark texture with a red, deep-green or black vignette, with
  subtle grain and smoke or dust overlays.
- Type: big kinetic headline words that pop or fade in one by one, in a heavy condensed serif or display
  face, white or cream, with the key word in an accent colour.
- Labels: torn-paper labels for key phrases.
- Charts: simple animated bar or comparison charts, a gauge, a counter that ticks up, grids of dots for
  "1 in N".
- Real photos as polaroids or newspaper clippings with a slight tilt and a drop shadow. Use the slow
  Ken Burns pan only on real, sharp, credited photos.
- Maps with a highlighted location; scales of justice and icons for abstract ideas.
- Palette: one of our 4 palettes, chosen to suit the topic. The red/green/black "paper" look is welcome.
- Pacing: a new visual every 2-4 seconds, synced to the voiceover sentence by sentence.

Build each beat as an HTML scene, render frames or short clips with Playwright, then assemble everything
with ffmpeg: concat plus xfade, the voiceover, and a very low ambient bed only if it is generated by you
(no copyrighted music).

## 5. Media rules
- Never use other channels' or pages' video footage.
- Allowed media:
  - real news photos, credited ("Photo: Prothom Alo");
  - official or public-domain or Creative Commons material, credited;
  - maps you draw from public data;
  - charts and graphics you make.
- Use no AI-generated images of real people or events.

## 6. Captions and on-screen subtitles
- Burn in English subtitles: 1-2 lines at a time, in the lower third, white with a dark shadow.
- The post caption has:
  - a hook line;
  - 3-5 short lines summarising the video;
  - "Sources: ...";
  - 5-7 hashtags (#documentary #Bangladesh ...).
  - It has no URLs.

## 7. Publish (Thursday 9:00 PM Dhaka; start building early so it is ready by then)
1. Export an H.264 mp4 (AAC audio, under about 90 MB) to docs/<date>/video.mp4. Commit and push it, then wait
   until the raw.githubusercontent.com URL returns 200. If the file is too big for that, lower the bitrate
   (crf 23-26).
2. If it is earlier than 20:55 Dhaka time, wait until 21:00.
3. Publish to Instagram:
   - POST /17841425414075098/media with media_type=REELS, video_url=<raw url>, caption=<caption> and
     share_to_feed=true.
   - Poll status_code until it is FINISHED. Video can take several minutes.
   - Then POST media_publish.
   - Then GET the permalink.
4. Publish to the Facebook Page. Use the page token in one command, never printed:
   ```
   PT=$(curl -sg "https://graph.facebook.com/v21.0/1427873580419744?fields=access_token" | python3 -I -c "import json,sys;print(json.load(sys.stdin).get('access_token',''))"); curl -sg -X POST "https://graph-video.facebook.com/v21.0/1427873580419744/videos" --data-urlencode "file_url=<raw url>" --data-urlencode "description=<caption>" --data-urlencode "access_token=$PT"
   ```
5. Append an entry to posted.json with "type":"documentary", the topic, the sources, the media_id, the
   permalink and fb_post_id. Push.
6. Send the user the video plus both links with SendUserFile, and send a push notification:
   "সাপ্তাহিক ডকুমেন্টারি পোস্ট হয়েছে: <topic>".

If the topic touches the HOLD rule (crime or court cases naming people, allegations against named people,
single-source facts), do not publish. Send the finished video and caption to the user as
"HELD for approval: documentary".
