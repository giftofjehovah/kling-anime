---
name: kling-anime
description: Write shot-by-shot Kling 4.5 prompts for hand-drawn 2D anime scenes and sakuga fights, lint them, and improve them through 480p drafts. Use when the user wants an anime clip, an anime fight, an AI anime episode, or a Kling anime prompt, or pastes a Kling prompt to improve.
---

# Kling anime

Turn an anime idea into a Kling 4.5 prompt that directs every shot, then improve it through cheap drafts. The section order comes from K.D.Wilson's video [You're Using Kling 4.5 Wrong for AI Anime](https://youtu.be/vHxcw_Vio70). Two finished prompts in this format are in `examples/`.

## What Kling 4.5 Preview does

- One generation runs 3 to 45 seconds and accepts a prompt of up to 16,000 tokens.
- Every clip has stereo sound. A quoted line comes back spoken and lip-synced in the language you name.
- There is no seed. The same prompt gives a new take on every run.
- Every 480p clip is a draft. Its draft ID renders the same take, with the same soundtrack, at 1080p.
- It accepts a first frame image, or a first and a last frame. It does not accept character reference images.
- The `duration` and size parameters override anything the prompt says about length or aspect ratio.

## Workflow

1. **Pin the brief.** Use these defaults for anything the user did not give, and say which ones you picked. Ask only when the idea itself is missing.
   - Duration is 15 seconds for one fight. Use 30 to 45 seconds for a scene with an arc.
   - Aspect ratio is 16:9. Use 21:9 for wide traveling action and 9:16 for Shorts.
   - Mode is text only. Use a first frame key image when a character must match across clips.
   - Cast is at most two fighters per clip. Give each one two or three loud features and one accent color, because a plain design changes between cuts.
   - Dialogue is one or two short lines in Japanese. Give the user an English translation of every line.
   - Look is "hand-drawn 2D anime", which gives flat cel shading and hard shadows. "Anime film" gives rim light, bloom, and soft focus instead. Pick one on purpose.
2. **Find the device.** Pick one visual rule that the whole scene obeys and that the camera can show. The examples use steam as a third fighter and rain that draws the speed. Name the device in SCENE CONTEXT. If it is a law of the world, also write it as `RULE:` in LOCATION MAP. Show it in the first shot and at the climax.
3. **Beat the scene** with the beat table below. Scale the times to the duration.
4. **Write the prompt** to `<scene-slug>.md` in the working directory. Follow "Prompt sections" and "Shot lines". Take lens, camera, impact frame, smear, and timing terms from [the sakuga vocabulary](references/sakuga-vocabulary.md).
5. **Lint the prompt.** Run `python3 scripts/lint_prompt.py <scene-slug>.md`. Fix every `ERROR`. Fix each `WARN` or keep it on purpose.
6. **Check what the linter cannot.** Go through the review list below.
7. **Draft it.** Follow "Drafts and iteration".

## Beats

A fight needs speed contrast. Put stillness before every burst. A clip that moves at one speed reads as floaty slow motion.

| Beat | Share of the clip | What happens | Camera |
|---|---|---|---|
| Hook | 5 to 10% | A macro or contact shot that shows the device | Close and low |
| Exchange | 20 to 30% | A readable combination, written as strikes joined by "then" | Racing alongside, a jolt on each clash |
| Escalation | 15 to 25% | A bigger move that breaks part of the location | Crash zoom, top-down, or whip pan |
| Impact | About 10% | One to three impact frames | Dead still |
| Silence | About 10% | A held pose before the last move, with no music | Locked off |
| Climax | About 10% | The decisive hit and the largest damage | Tracking, with the hardest shake |
| Aftermath | 10 to 15% | The result and one short spoken line | Low and steady, with a blurred foreground object |

For a scene without a fight, use setup, build-up, turning point, and payoff. Give each stage one event that the camera can film, such as a letter torn in half. "She gets angry" gives the model nothing to film. Direct acting through the body. A clenched jaw reads on screen, and "nervous" leaves the model to guess. Put a spoken line after the reaction it answers.

## Prompt sections

Write each header in capitals on its own line, in this order. The linter checks the headers and their order.

| Section | Contents |
|---|---|
| SCENE CONTEXT | First sentence: the length as "N-second", the medium, and the genre. Then the device, the exact cast count and names, and the tone in a few words. |
| CHARACTERS | One line per character that starts with `NAME:`. Give age and build, hair, outfit, an accent detail marked "(his accent)", and the power or weapon. |
| LOCATION MAP | The place, its fixed landmarks, and where each fighter starts. Add `RULE:` for a law of the scene. |
| FIRST FRAME | `COMPOSITION:` the message of the frame, camera height, lens, tilt, what sits on which third, the one lit pocket, and a contrast pair. With a key image attached, write only the platform's image line, such as `Use <<<image_1>>> as the first frame.` |
| OPTICS | Optional. Lens per kind of shot, in degrees or millimeters. Leave it out when every shot line names its lens. |
| CAMERA LIFE | The camera as an operator inside the fight, and the moments when it holds still. State the screen direction, such as "REN always attacks from screen left to screen right". |
| SHOTS | One line per shot. See "Shot lines". |
| PHYSICS | Weight, debris shapes, liquids, cloth, and what each power does to each surface. |
| LIGHTING | Start with `Lock:`. Give the time of day, the light sources, what glows in which color, and the single burst of light. |
| AUDIO | One music instrument with a plan tied to timecodes, the silence window, and every sound effect by name. |
| STYLE | Line art, shading, backgrounds, effects drawing, palette, and timing on ones, twos, or threes. |
| QUALITY | Stable faces, hair, and outfits in every shot, five-finger hands, and readable hits. |
| POSITIVE CONSTRAINTS | Rules for every shot, written as positives: thirds and diagonals, screen direction, cut type, blood color, signs as abstract shapes, dialogue language, original designs. |
| LEAVE OUT | Optional. One line of exclusions, such as "subtitles, on-screen text, watermarks". Kling accepts negative instructions here. |

Keep realism words such as "photoreal", "Unreal Engine", and "8K" out of the prompt. They pull a 2D clip toward 3D rendering, and the linter flags them.

## Shot lines

Each shot line says where the camera is, what the camera does, and what happens, in that order:

`0:06–0:10 Camera races low beside SHIMO. She skates on a ribbon of ice that she lays with every step...`

- Write the range as `0:00–0:02` or `1–2.5s`. The ranges start at 0, touch end to end, and stop at the duration. The model fills a gap with a shot you did not ask for.
- Give each shot its camera height in meters and its lens in degrees or millimeters, unless OPTICS covers it.
- Put at least one sakuga element in every shot: an impact frame, a smear, a camera move, or a strong angle.
- Hold the camera still on impact frames and in the silence. Let it shake everywhere else.
- Smear only the fastest move in a shot. Smears on every move turn the clip to mush.
- Keep one camera setup per shot. Chain several strikes inside it with "then".
- Put a spoken line last in its shot, as `REN says in Japanese: 「いい雨だ。」`. Let one person speak at a time. Leave time for a pause, because a rushed line loses its delivery. In English, about two words per second fits.
- On a pull-back, say how large the subject is at the end. Otherwise the subject can end a few pixels tall.
- Shots join with hard cuts unless the line calls the move continuous.

## Review list

- The device appears in the first shot and at the climax.
- No shot breaks the stated screen direction.
- The silence window in AUDIO has the same range as a held shot in SHOTS.
- Every power and weapon in CHARACTERS has a behavior in PHYSICS and a light in LIGHTING.
- Blood is a graphic shape, such as ink-black liquid or flat red blots, and signs show abstract shapes instead of text.
- For commercial work, the prompt names no studio, show, or franchise. Describe the look in plain words.

## Drafts and iteration

If a Kling or Higgsfield MCP tool is connected, submit the drafts yourself. Otherwise give the user the prompt file and the settings: duration, aspect ratio, and 480p.

1. Run the prompt two or three times at 480p. Set `duration` and the aspect ratio as parameters that match the prompt.
2. Judge everything except fine texture in the drafts: staging, motion, the timing of each shot, faces, and sound. The 1080p render keeps the take and its soundtrack.
3. Check each shot. The camera is where the line says, the action lands inside its range, the faces stay on model, and every hit reads.
4. Fix the prompt, then draft again. Change only the shot lines that failed and keep the rest word for word, so the next drafts compare cleanly. When the drafts disagree on something the prompt left open, name it in the prompt.
5. Render the best draft at 1080p by sending only its draft ID. Runware's docs keep drafts for 14 days, but VidGuy saw drafts expire after about an hour. Render the keepers in the same sitting.
6. Repair an over-smeared frame in post. Export the frame, fix it in an image model such as Nano Banana together with a character key image, and swap the fixed frame back in your editor.

## A cast across clips

A text prompt does not hold a face steady between generations.

- Make a key image for the opening of each clip with an image model, from one character design. Attach it as the first frame and describe only what moves.
- Copy CHARACTERS, STYLE, LIGHTING, and QUALITY word for word into every clip of an episode.
- For a transformation or a power-up, attach a first and a last frame. Make the last frame an edit of the first.
- If a first frame is not enough, use Kling 4.0, which accepts character reference images.

## Sources

Checked on 2026-12-18. Update "What Kling 4.5 Preview does" when the full Kling 4.5 release ships.

- [Kling 4.5 Preview announcement](https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access)
- [Runware Kling 4.5 Preview guides](https://runware.ai/docs/models/klingai-video-4-5-preview/guides/prompting): prompting, long takes, dialogue, first and last frame, and draft mode
- [VidGuy anime tests](https://www.vidguy.ai/blog/how-to-make-ai-anime-with-kling-4-5)
- [K.D.Wilson, You're Using Kling 4.5 Wrong for AI Anime](https://youtu.be/vHxcw_Vio70)
