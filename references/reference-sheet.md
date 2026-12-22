# Reference sheet as the first frame

Use this where Kling 4.5 Preview has no Reference mode. It reads a sheet of numbered panels given as the first frame. One sheet holds the cast and the place through every shot of a run, and the same sheet serves every clip of a scene.

The method and the results below come from one creator's 15 generations: Quirkonicle, [Kling 4.5 Guide](https://youtu.be/AwmyqHcntI0). Test it on one draft before you build an episode on it.

## Draw the sheet

Make it in an image model at the clip's aspect ratio, with a number in the corner of each panel.

- Two large face panels of the lead, front and three-quarter. A small face came back older and sharper in every close-up.
- One full figure of each named character.
- The location, empty, in the scene's light.
- For a crowd, line-ups in which every person is different. One soldier on the sheet came back as twenty copies of him.

Kling copies everything on the sheet, including mistakes. Check scars, sleeves, and weapon sides in every panel. Leave out expression panels: a panel of six fight faces pulled the lead off model and put a cut on the wrong eyebrow.

## Write the prompt

Put this section above SCENE CONTEXT, after the platform's image line if it needs one:

```
START FRAME RULE
The video opens on a still reference sheet that is not part of the film: numbered design panels. Hold the sheet completely still for 6 frames only (a quarter of a second), then HARD CUT into the film. The sheet never returns. The film is full-frame animation with no panels, borders, or numbers. People, clothes, and the place look exactly as in their panels. Poses, framing, and action come only from this text. All times count from the cut.
```

Keep "only (a quarter of a second)" and "The sheet never returns". Without them the sheet stayed on screen for five seconds. If the device is a manga page, replace "with no panels, borders, or numbers" with "that never shows the sheet's own panels or numbers".

- **CHARACTERS**: name the panels after the colon, such as `REN: face in panels 1 and 2, full figure in panel 3.` Then describe the lead's face shape, cheeks, jaw, nose, and brows, and close with the drift to refuse: "Never older, gaunter, or sharper."
- **Crowd**: give each person a few words, such as "the tall one with the eyepatch".
- **LOCATION MAP**: name the location panel.
- **FIRST FRAME**: describe the first frame of the film, after the cut.
- **Unused panels**: switch them off by number and say where those people are, such as "Ignore panels 5 and 6. All twenty retainers lie beaten. Only REN and KURODA are on their feet."

## Set the duration

The sheet uses up part of the clip. Set the `duration` parameter two seconds longer than the length in SCENE CONTEXT, which leaves 43 seconds for the film. Trim the sheet off the start in the edit.
