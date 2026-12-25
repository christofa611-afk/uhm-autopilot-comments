# Standing Facebook policy rule (applies to EVERY production, no exceptions)
Every script, image prompt, caption, title, description, hashtag and first comment passes gate.py before hosting. Any FAIL blocks publishing until the asset is fixed and re-rendered.

## Enforced automatically by gate.py
1. Format: Reels 30-60 s, 1080x1920; episodes 180-480 s, 1920x1080; cuts every <=5 s; loudness -15.5 to -12.5 LUFS.
2. Hook and ending: no slow openers ("In the year", "Once upon", "Hello", "Welcome back"); last line ends with a question.
3. Engagement bait (Meta Recommendation Guidelines): no "like if", "comment yes/amen", "share with/if", "tag a friend", "type yes", "vote by reacting", "follow for part 2", "don't scroll", "only 1% will".
4. Graphic or sensitive (Community Standards, violent/graphic content): no blood, gore, torture, whips, shackles/chains, corpses, beheading, mutilation, nudity, suicide, self-harm, slave auctions, executions.
5. Hate speech / dehumanizing language: blocked word list (slurs and "savage", "primitive tribe", "barbaric natives", "subhuman", "inferior race" style framing).
6. Misinformation and clickbait: no "100% proof", "scientists admit", "they don't want you to know", "banned history", "the real truth they hid"; any claim of an unproven theory must carry DEBATED/THEORY/UNPROVEN wording in script.
7. AI transparency: caption must contain "AI-generated"; on-screen label always burned in; is_ai_generated=true set via Graph API when a Page token is available.
8. Discovery metadata: 3-5 hashtags, episode titles 60-90 chars and include a searchable entity (person, empire, place).
9. Audio rights: only Piper TTS voice and score/ambience synthesized in render.py. No external music files are ever loaded (gate checks the render log).
10. Originality: scripts written fresh each day; visuals generated fresh each day; no third-party footage.

## Enforced by the writer (checked in daily log)
- Slave-trade arcs: tell through treaties, finance, logistics, politics, resistance and survival; never physical brutality.
- Sieges/shipwrecks: strategy, navigation and decisions; no injuries or bodies.
- Distinguish DOCUMENTED (with named source) from DEBATED on screen.
- Respectful portrayal of every people and faith; no stereotypes.
