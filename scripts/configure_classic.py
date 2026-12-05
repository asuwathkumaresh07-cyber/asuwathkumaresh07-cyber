"""Keep professional project copy while moving the visual identity to classic Naruto."""
from pathlib import Path
import json

root=Path(__file__).resolve().parent.parent
config=json.loads((root/'scripts/heading_motion.json').read_text(encoding='utf-8'))
copy={
 'about':('HIDDEN LEAF DEVELOPER FILE','Rank: Genin. Confidence: Hokage. Build status: do not ask.'),
 'main-quests':('MISSION SCROLLS: ACTUAL PROJECTS','Less filler than the anime. Slightly more npm install.'),
 'sidequests':('SIDE QUESTS. THE FILLER ARC.','One weekend project became a whole season. Nobody approved the budget.'),
 'loadout':('THE FORBIDDEN JUTSU LOADOUT','Ninjutsu. Genjutsu. npm install. One of these is still terrifying.'),
 'training':('TRAINING ARC: READ THE SCROLL.','Kakashi said read the docs. I chose character development instead.'),
 'debug':('TALK-NO-JUTSU VS THE COMPILER','I gave a heartfelt speech. It returned 47 type errors.'),
 'activity':('THE VILLAGE DEMANDS RECEIPTS','My contribution graph has more continuity than my sleep schedule.'),
 'previews':('BONUS EPISODES. SKIP NOTHING.','The demo is moving. So is the deadline. Fascinating.'),
 'motion':('ANIMATION-NO-JUTSU: ACTIVE.','The background has more energy than me before a code review.'),
}
characters=['kakashi','naruto','naruto-smile','sasuke','naruto','kakashi','sasuke','naruto-smile','kakashi','naruto','naruto-smile','sasuke','naruto','kakashi']
for i,h in enumerate(config):
    if h['id'] in copy:h['title'],h['subtitle']=copy[h['id']]
    h['character']=characters[i]
    h['paper']=i%2==0 or h['professional']
(root/'scripts/classic_theme.json').write_text(json.dumps(config,indent=2)+'\n',encoding='utf-8')
print('Configured classic orange / ink / parchment theme and four character clips.')
