# Breakdown tagging

Breakdown tags mark cast, props, wardrobe and other production elements in the script. Final Draft files preserve the tags.

## Tag selected text

1. Select the text in the script, for example the word "revolver" in an action line.
2. Choose Tools > Tag Selected Text….
3. Pick a Category: Cast Members, Background Actors, Stunts, Vehicles, Props, Special Effects, Wardrobe, Makeup/Hair, Animals, Music, Sound, Set Dressing, Visual Effects, Miscellaneous.
   There is no Location category: Cold Open reads locations from scene headings, for the Locations report and scheduling exports.
4. Give the element a name.
5. Optionally check Replace other tags inside this selection.
6. Choose Apply breakdown tag.

**Remove tags from selection** leaves the text in place. You can use the same element again.

## Suggestions

![Breakdown panel with suggestions](images/panel-breakdown.png)

Open View > Right Sidebar > Breakdown or Tools > Suggest Breakdown Tags. The panel lists speaking roles from the current scene’s character cues.

If you haven't set up AI yet, choose **Set up AI…**, then **Suggest for this scene** to get tag suggestions from your [AI provider](ai.md). **Suggest for every scene** requires ChatGPT or an API key. Check the tags you want, then choose **Tag N suggestions**. To tag words you selected in the script instead, choose **Tag Selected Text…**.

Untagged suggestions and your edits to them stay with the scene until you close the script. A request keeps running if you move to another scene.

## Review

1. View > Show Breakdown Tags underlines every tagged passage in the script.
2. Tools > Reports… > Tags by scene (and Tags by tag) lists every tagged element across the script.
3. View > Show Breakdown Tags again turns the overlay off.

## Handoff with the tags

Tags export in `.fdx` files in Final Draft's tag form. They are what [the Backlot import](backlot.md) reads, and File > Export Movie Magic Scheduling (.sex)… derives its breakdown from them.

## Video walkthrough

[Tag a prop and send a draft to Backlot](videos/breakdown-to-backlot.mp4) · [Captions](videos/breakdown-to-backlot.srt). See [all videos](videos/index.md).
