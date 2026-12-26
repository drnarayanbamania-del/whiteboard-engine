# board.json — supported starter schema

The renderer uses 1280×720 pages at the selected FPS. Each page lasts from its start time to the next page start; the final page lasts to the audio end (or five seconds beyond the final page start for a silent preview). Times are seconds on the narration clock.

Example:
```json
{"fps":30,"image_mode":"automatic","style":{"theme":"white","progress":true},"pages":[
 {"type":"title","start":0,"lines":[{"text":"आज का क्विज़","size":"xl"}]},
 {"type":"question","start":5,"number":1,"total":1,"question":{"text":"भारत की राजधानी क्या है?"},"options":[{"label":"A","text":"मुंबई"},{"label":"B","text":"नई दिल्ली"}],"answer":{"label":"B"}},
 {"type":"outro","start":18,"lines":[{"text":"धन्यवाद","size":"xl"}]}
]}
```

Supported page types: title, question, notes, visual, outro. Supported visual kinds: map, image, chart, tree, cycle, icons, number. In this MVP, visual cards are simplified; map geometry and animated drawing are not implemented yet.

Image mode values are automatic (default), upload, mixed. The validator checks project-relative asset paths and requires an image source in upload mode for image visual pages. Automatic and mixed image generation are not implemented in this MVP.
