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
- Every platform accepts a first frame image, or a first and a last frame. Higgsfield also has a Reference mode with up to 10 images of characters, places, and props. On kling.ai there was no Reference mode on 2026-12-19, but the first frame can be a [reference sheet](references/reference-sheet.md).
- It adds music only when the prompt asks for it.
- The `duration` and size parameters override anything the prompt says about length or aspect ratio.

## Workflow

If a shot plan already exists, such as one from the anime-director skill, it decides the story, beats, cast, look, and format. Skip steps 2 and 3, and use the defaults in step 1 only for what the plan leaves open.

1. **Pin the brief.** Use these defaults for anything the user did not give, and say which ones you picked. Ask only when the idea itself is missing.
   - Duration is 15 seconds for one fight. Use 30 to 45 seconds for a scene with an arc. When the drafts of a longer fight lose motion, split it into clips of about 15 seconds.
   - Aspect ratio is 16:9. Use 21:9 for wide traveling action and 9:16 for Shorts.
   - Mode is text only. Use images as described in "A cast across clips" when a character must match across clips, or when two characters look alike, because Kling swaps similar faces mid-fight.
   - Cast is at most two named fighters per clip. Four worked with a reference image each, but Kling skipped some of the written strikes. A crowd needs a reference image or sheet. Give each fighter two or three loud features and one accent color, because a plain design changes between cuts. Draw a power in its owner's accent color, so a hit shows whose it is.
   - Dialogue is one or two short lines in Japanese. Give the user an English translation of every line.
   - Look is "hand-drawn 2D anime", which gives flat cel shading and hard shadows. "Anime film" gives rim light, bloom, and soft focus instead. Pick one on purpose.
2. **Find the device.** Pick one visual rule that the whole scene obeys and that the camera can show. The examples use steam as a third fighter and rain that draws the speed. Name the device in SCENE CONTEXT. If it is a law of the world, also write it as `RULE:` in LOCATION MAP. Show it in the first shot and at the climax.
   - Look for it in the camera (bolted to a tumbling train car), time (the fight runs in reverse), the medium (a manga page whose borders are walls), a constraint (two fighters chained together), or light (a shadow that fights on its own).
   - Test it. You can say the device and its rule in one phrase each, a viewer sees the rule without an explanation, and the ending comes out of the rule. Two chained fighters end the fight by breaking the chain together.
   - Write the scene in one sentence: who, why, how each one moves, and how it ends. Every later choice follows from it.
3. **Beat the scene** with the beat table below. Scale the times to the duration.
4. **Write the prompt** to `<scene-slug>.md` in the working directory. Follow "Prompt sections" and "Shot lines". Take lens, camera, impact frame, smear, and timing terms from [the sakuga vocabulary](references/sakuga-vocabulary.md).
5. **Lint the prompt.** Run `python3 scripts/lint_prompt.py <scene-slug>.md`. Fix every `ERROR`. Fix each `WARN` or keep it on purpose.
6. **Check what the linter cannot.** Go through the review list below.
7. **Draft it.** Follow "Drafts and iteration".

## Beats

A fight needs speed contrast. A clip that moves at one speed reads as floaty slow motion. Both fighters keep moving through an exchange, and every block or dodge starts the next attack. Save the one held pose for the silence before the climax.

| Beat | Share of the clip | What happens | Camera |
|---|---|---|---|
| Hook | 5 to 10% | A macro or contact shot that shows the device | Close and low |
| Exchange | 20 to 30% | A readable combination, written as strikes joined by "then" | Racing alongside with a light sway |
| Escalation | 15 to 25% | A bigger move that breaks part of the location | Crash zoom, top-down, or whip pan |
| Impact | About 10% | One to three impact frames | Dead still |
| Silence | About 10% | A held pose before the last move, with no music | Locked off |
| Climax | About 10% | The decisive hit and the largest damage | Tracking, with the hardest shake |
| Aftermath | 10 to 15% | The result and one short spoken line | Low and steady, with a blurred foreground object |

- **Open on an event.** In a standalone clip, the first second shows something happening: an object flying at the lens, a strike already in flight, or an impossible image. A wide shot of the location or a hero who stands and looks is a weak opening.
- **Link the shots.** Each shot is a consequence of the one before it. Cut a shot that can go without loss.
- **Give the fight a tactic.** A list of cool moves came back as fighters taking turns. Let one fighter set a trap or show a habit, let the other read it, and let that decide the ending. A limit helps, such as a puncher who needs her feet planted.
- **Pay off an object.** Put a thing from the opening, such as a bell or a signal light, in LOCATION MAP and bring it back in the ending.
- **Change the moves.** Give every exchange a new kind of move, such as elbows, a grab, a throw, or a power, and make the destruction grow.
- **End small.** After a huge climax, a dry everyday line such as "Sorry about the mountains" closes the scene.

For a scene without a fight, use setup, build-up, turning point, and payoff. Give each stage one event that the camera can film, such as a letter torn in half. "She gets angry" gives the model nothing to film. Direct acting through the body. A clenched jaw reads on screen, and "nervous" leaves the model to guess. Put a spoken line after the reaction it answers.

## Prompt sections

Write each header in capitals on its own line, in this order. The linter checks the headers and their order.

| Section | Contents |
|---|---|
| START FRAME RULE | Only with a reference sheet. Copy the block from [the reference sheet guide](references/reference-sheet.md). |
| SCENE CONTEXT | First sentence: the length as "N-second", the medium, and the genre. Then the scene in one sentence, the device, the exact cast count and names, and the tone in a few words. |
| CHARACTERS | One line per character that starts with `NAME:`. Give age and build, hair, outfit, an accent detail marked "(his accent)", the power or weapon, and how the character fights, such as "reckless, feints" or "few steps, one clean cut". Describe the voice of anyone who speaks. |
| LOCATION MAP | The place, its fixed landmarks, and where each fighter starts. Say who else is in view and in what state, such as "the guards all lie beaten". Add `RULE:` for a law of the scene. |
| FIRST FRAME | `COMPOSITION:` the message of the frame, camera height, lens, tilt, what sits on which third, the one lit pocket, and a contrast pair. With a key image attached, write only the platform's image line, such as `Use <<<image_1>>> as the first frame.` |
| OPTICS | Optional. Lens per kind of shot, in degrees or millimeters. Leave it out when every shot line names its lens. |
| CAMERA LIFE | The camera as an operator inside the fight, and the moments when it holds still. State the screen direction, such as "REN always attacks from screen left to screen right". |
| SHOTS | One line per shot. See "Shot lines". |
| PHYSICS | Weight, debris shapes, liquids, cloth, and what each power does to each surface. |
| LIGHTING | Start with `Lock:`. Give the time of day, the light sources, what glows in which color, and the single burst of light. |
| AUDIO | One music instrument with a plan tied to timecodes, the silence window, and every sound effect by name. Write "No music" when the score is added in the edit. |
| STYLE | Line art, shading, backgrounds, effects drawing, palette, and timing on ones, twos, or threes. |
| QUALITY | Stable faces, hair, and outfits in every shot apart from damage written in SHOTS, five-finger hands, and readable hits. |
| POSITIVE CONSTRAINTS | Rules for every shot, written as positives: thirds and diagonals, screen direction, cut type, blood color, signs as abstract shapes, dialogue language, original designs. |
| LEAVE OUT | Optional. One line of exclusions, such as "subtitles, on-screen text, watermarks". Kling accepts negative instructions here. |

Keep realism words such as "photoreal", "Unreal Engine", and "8K" out of the prompt. They pull a 2D clip toward 3D rendering, and the linter flags them.

## Shot lines

Each shot line says where the camera is, what the camera does, and what happens, in that order:

`0:06–0:10 Camera races low beside SHIMO. She skates on a ribbon of ice that she lays with every step...`

- Write the range as `0:00–0:02` or `1–2.5s`. The ranges start at 0, touch end to end, and stop at the duration. The model fills a gap with a shot you did not ask for.
- Give each shot its camera height in meters and its lens in degrees or millimeters, unless OPTICS covers it.
- Say what moves besides the main action, because Kling leaves anything you do not describe still. In a quiet shot, time the action to the second and add an `Also moving:` list, such as `Also moving: his chest rises and falls, steam curls off the cup, his sleeves stir, rain pours off the eave.`
- Write what the lens sees and leave out what a character intends. "The captain signals the spearmen" came back as a captain posing with two fingers up. "The captain's arm drops and ten spears swing level" can be filmed.
- Put at least one sakuga element in every shot: an impact frame, a smear, a camera move, or a strong angle.
- Hold the camera still on impact frames and in the silence. In a fight, give it a light handheld sway everywhere else unless the shot line says static, and a hard jolt only on the decisive hits. In the silence the bodies hold too, so keep rain, cloth, or breath moving.
- Size the effects. Ordinary hits get small sparks, dust, and air streaks. Save flashes, impact frames, and shockwaves for two or three decisive hits, and the full-screen effect for the climax. A take with a flash and a shake on every hit stuttered.
- Smear only the fastest move in a shot. Smears on every move turn the clip to mush.
- Keep one camera setup, one main camera move, and one exchange per shot. Chain the three to five actions of the exchange with "then".
- Frame an exchange wide enough to show both fighters at full height and what breaks around them. Keep macro shots and object inserts to the hook, the build-up to the silence, and the aftermath. The exception is an insert under half a second that reveals the tactic, such as an eye flicking to her planted feet.
- Carry damage forward. Write the torn sleeve or the cut in the shot where it happens, and name it again in later shots. When a location image shows the place intact, say that the damage overrides the image.
- Pan slowly across a row of faces, without sway, and add "every frame in crisp, clean focus, the camera moves slowly, like a camera on rails". A fast pan strobes at 24 frames per second.
- Show a person lying down from a low side angle or a high three-quarter angle. A straight-down camera came back with him standing up.
- For a match cut, write both images as one continuous beat, such as a firefly's glow that fills the frame and becomes light in cupped hands.
- Put a spoken line last in its shot, as `REN says quietly in Japanese: 「いい雨だ。」`. Give the tone before the language. Let one person speak at a time. In a fight the speaker keeps moving. Leave time for a pause, because a rushed line loses its delivery. In English, about two words per second fits.
- On a pull-back, say how large the subject is at the end. Otherwise the subject can end a few pixels tall.
- Shots join with hard cuts unless the line calls the move continuous.

## Review list

- The device appears in the first shot and at the climax, and the ending comes out of its rule.
- No two exchanges use the same kind of move, and no fighter stands and waits for a turn.
- Large effects land only on the decisive hits.
- Every shot has motion besides the main action, and the silence is not a frozen picture.
- No shot breaks the stated screen direction.
- Everyone who could be in view has a stated position, including the beaten and the bystanders.
- The silence window in AUDIO has the same range as a held shot in SHOTS.
- Every power and weapon in CHARACTERS has a behavior in PHYSICS and a light in LIGHTING.
- Blood is a graphic shape, such as ink-black liquid or flat red blots, and signs show abstract shapes instead of text.
- The prompt names no studio, show, franchise, or existing character, and no design resembles one. Lookalikes of a famous cast got every generation flagged. Describe the look in plain words.

## Drafts and iteration

If a Kling or Higgsfield MCP tool is connected, submit the drafts yourself. Otherwise give the user the prompt file and the settings: duration, aspect ratio, and 480p.

1. Run the prompt two or three times at 480p. Set `duration` and the aspect ratio as parameters that match the prompt. With a reference sheet, set `duration` two seconds longer.
2. Judge everything except fine texture in the drafts: staging, motion, the timing of each shot, faces, and sound. The 1080p render keeps the take and its soundtrack.
3. Check each shot. The camera is where the line says, the action lands inside its range, the faces stay on model, and every hit reads. Look for faces that turn older or sharper, cloned extras, and people standing who should be down. Listen to every spoken line, because speech is less reliable than the other sound, and pick a take that says it right.
4. Fix the prompt, then draft again. Change only the shot lines that failed and keep the rest word for word, so the next drafts compare cleanly. When the drafts disagree on something the prompt left open, name it in the prompt.
5. Render the best draft at 1080p by sending only its draft ID. Runware's docs keep drafts for 14 days, but VidGuy saw drafts expire after about an hour. Render the keepers in the same sitting. When no draft is right all the way through, render the two or three that hold the best parts and cut them together.
6. Repair an over-smeared frame in post. Export the frame, fix it in an image model such as Nano Banana together with a character key image, and swap the fixed frame back in your editor.
7. When you cut a clip into pieces, trim two frames off both ends of each piece. Kling's own cuts can leave a single flash frame. Slow a pan that is too fast in the edit. If the camera barely moves, paint out a small mistake with one clean background image.
8. For a hand-drawn feel, drop the action shots to 12 frames per second in the edit and hold the frame for a beat on the decisive hits. Kling renders smooth motion even when the prompt says "on twos". Leave pans and quiet acting at 24.

## A cast across clips

A text prompt does not hold a face steady between generations.

- On Higgsfield, use Reference mode for a cast that repeats. Attach one image per character and one of the empty location, in the same order for every clip. Choose Precision, because it follows a written shot list, while Director fills in its own shots.
  - Tag every attached image, or Kling ignores it. Use the tag the platform inserts, such as `@image1` or `<<<image_1>>>`, after the colon: `REN: <<<image_1>>>, lean swordsman...`.
  - Add to SCENE CONTEXT: "Never show the reference images. The first frame is already inside the scene."
- Without a Reference mode, use a numbered [reference sheet](references/reference-sheet.md) as the first frame. It also holds the location and a varied crowd. It costs two extra seconds per clip and a trim.
- When the opening composition matters most, make a key image for the opening of each clip with an image model, from one character design. Attach it as the first frame and describe only what moves.
- Copy CHARACTERS, STYLE, LIGHTING, QUALITY, and the screen-direction sentence word for word into every clip of an episode.
- For a transformation or a power-up, attach a first and a last frame. Make the last frame an edit of the first.
- For video references or more than two keyframes, use Kling 4.0, which runs up to 30 seconds.

## Sources

Checked on 2026-12-18. Update "What Kling 4.5 Preview does" when the full Kling 4.5 release ships.

- [Kling 4.5 Preview announcement](https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access)
- [Runware Kling 4.5 Preview guides](https://runware.ai/docs/models/klingai-video-4-5-preview/guides/prompting): prompting, long takes, dialogue, first and last frame, and draft mode
- [VidGuy anime tests](https://www.vidguy.ai/blog/how-to-make-ai-anime-with-kling-4-5)
- [K.D.Wilson, You're Using Kling 4.5 Wrong for AI Anime](https://youtu.be/vHxcw_Vio70)
- [Quirkonicle, Kling 4.5 Guide](https://youtu.be/AwmyqHcntI0), checked on 2026-12-22: reference sheet, stillness, crowds, pans, and flash frames, from one creator's 15 generations
- [Dyyhoang, Master AI Anime](https://higgsfield.ai/@dyyhoangaiker/blogs/master-ai-anime-breakdown-a-film-by-dyyhoang) and [its video](https://www.youtube.com/watch?v=gYwDrF72sqE), checked on 2026-12-22: effect sizes, tactics, continuous exchanges, and the 12 frames per second edit, from one creator's two fights
- The anime-scene-prompter skill, 2026-12-19 version: device test, opening event, payoff, move variety, and full-height framing
- [Higgsfield multi-shot guide](https://higgsfield.ai/blog/kling-4-5-multi-shot-video), checked on 2026-12-22: Reference mode, Director and Precision, and music
