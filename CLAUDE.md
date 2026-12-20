# RuneQuest Phone Sheet: project notes

Notes for whoever (human or Claude) works on this repo next. Read this before changing anything.

## What this is
A phone-first character sheet for **RuneQuest: Roleplaying in Glorantha** (RQG), used by Bryan (GM) and his brother over Discord. It's a single static page hosted on **GitHub Pages** from the `main` branch root: https://brykspar82.github.io/rq-sheet/

## Files
| Path | What it is |
|---|---|
| `tools/index.src.html` | **The source of the whole app** (HTML + CSS + JS in one file). Edit this. |
| `tools/build.py` | Builds `index.html` from the source and embeds `characters/*.json` as demo data. |
| `index.html` | **Generated. Never edit by hand.** Run `python3 tools/build.py` after changing the source. |
| `characters/*.json` | One file per character (the file name is the character id, e.g. `vasana.json`). |
| `spells.json` | Shared spell library for all characters (Spirit, Rune, Sorcery). |
| `weapons.json` | Weapons list (stats only, from Bryan's core-rulebook tables; custom entries have `src:"custom"`). |
| `campaign.json` | Campaign home page data (created by the GM's first save; absent = empty page). |
| `manifest.webmanifest`, `icon*` | "Add to Home Screen" support. |
| `README.md` | Setup and usage guide for Bryan. |

## How saving works (important when committing)
- Each phone/browser saves straight to this repo through the GitHub contents API, using a fine-grained token (Contents: read/write, this repo only) stored in that browser. **Bryan and his brother save from the sheet all the time**, so the repo changes underneath you.
- **Always `git fetch` + rebase onto `origin/main` right before committing, and push to `main`.** Never force-push.
- Character saves send the whole character file. The spell library saves only the fields that were edited (an edit log), re-applied to a freshly fetched `spells.json`, so devices can't undo each other's spell edits. Don't go back to saving the whole library.
- `campaign.json` saves the same way as the spell library: fetch the newest file, apply only this device's change (GM fields, or one message add/reply/delete), PUT, retry once on conflict (`campUpdate`). Never write the whole file from a stale copy.
- Drafts are kept in localStorage per device; a banner offers "Keep my changes / Use GitHub version" if a character changed on GitHub since.

## Character file (main fields)
`name, player, homeland, occupation, cultName, clan, age, gender, reputation, ransom, folder` (folder groups the character list; the 12 premades are in "Premades"),
`characteristics {STR CON SIZ DEX INT POW CHA}`,
`attributes {hp, mp, mpCur, db, scd (spirit combat dmg), heal, dexSR, sizSR, move}`, `otherDamage`,
`runes {elemental{Darkness Water Earth Air Fire Moon}, power{Fertility Death Harmony Disorder Truth Illusion Stasis Movement}, form{Man Beast}}`,
`runeChecks{<rune name>: true}` (experience checks on runes), `runeState{<rune>:{state:"shaken"|"turmoil"}}`, `inspired[{name,kind,bonus,src,srcKind,once?}]` and `mood` (Augment, see below), `passions[{name,value,check}]`,
`hitLocations[{key,name,range,ap,hp,dmg}]`: keys `rleg lleg abd chest rarm larm head` (human); `rhl lhl hq fq rfl lfl head` (four-legged); centaur = four-legged keys + chest/arms/head. Unknown keys still work in the list but have no spot on the body diagram.
`armor[{name,ap,enc,covers[location names],notes}]`,
`weapons[{name,skill,skillRef?,dmg,sr,hp,enc,range,dbMode,wtype?}]` (`wtype` C/CT/H/I/S, guessed from the name by `guessWType` when unset) (`skillRef` = name of the skill the weapon uses, e.g. Battle Axe → "1H Axe", held javelin → "1H Spear"; when set, `skill` is copied from that skill on every render and the attack row shows the skill's experience box),
`skills[{cat,mod,list[{name,value,check,noCheck?}]}]`,
`spiritMagic[{name,pts,notes}]`, `cults[{name,rank,rp,rpCur,spells[{name,pts,rune}],notes}]`,
`sorcery{runes,techniques,spells[{name,pct,pts,intensity}],notes}`,
`gear[{name,qty,enc,notes,cat: "magic"|"everyday"}]`, `wealth`,
`companions[...]` (mounts, elementals, allies; own characteristics/attributes/attacks/skills/hitLocations, plus `passions` and `spiritMagic` cast at the companion's POW×5 with its own `attributes.mpCur`),
`bg{...}` (Background & Family worksheet), `background`, `notes`, `mounted{on,comp,ride}` (mounted combat; mount companions carry `training`: riding|cavalry|war).
`trackers[{name,value,log[]}]`: running totals shown at the top of the Character tab only when present (e.g. Vasana's "Battle Result Total" for the solo adventure The Battle for Dangerford); −1/+1/± amount/Undo, last 20 changes logged. Don't put the adventure's thresholds or paragraph numbers in the repo (adventure text, and spoilers for Bryan's brother).

## NPC / monster statblocks (GM)
- Picker → "👹 New NPC / monster" (GM device only): paste a statblock copied from a PDF; `parseStatblock` reads name/occupation, characteristics, attacks (damage bonus stripped → `dbMode`), hit locations, HP/Move/SR/MP/Rune points, Runes, skills (categorised via `STD_SKILLS`), passions, spirit magic, cult + Rune spells ("All common Rune spells" adds the 17 from the library; each spell's rune from the library, else the NPC's runes), reputation, ransom, allied/bound spirits (→ companions), and armor/gifts/footnotes (→ notes). Saved as `characters/npc-<name>.json` with `npc:true`, folder "NPCs".
- `npc:true` characters open as one compact statblock page (`renderStatblock`); "☰ Full sheet" or ✎ shows the normal tabs. They're hidden from the picker, the Party view and the party editor unless `isGM()` (page-only lock, the repo is public).
- Numbered copies: `copies[{name, dmg{<loc key>:n}, other, mpCur}]`, `copyCur` = active one. The active copy's wounds/MP live in the normal fields (`hitLocations[].dmg`, `otherDamage`, `attributes.mpCur`) so every existing damage/heal/MP button works; switching stores and loads them (`copyStore`/`copyLoad`). Roll labels and log lines use the copy name (`whoOf`). Rune points are shared by all copies.
- Only stats go in these files (same copyright rule as everything else).

## Fight screen (one on one) and passive shield
- "⚔ Fight screen" (top of the Combat tab, or ⚔ Fight in the character list): pick two characters (NPCs only listed on the GM device); `App.fight={a,b}` (remembered in `localStorage rq:fight`). Both are held in `App.fs[id]={char,sha,dirty,conflict}`; a capture-phase click/focusin hook (`fightHook`) calls `fightFocus(id)` for whatever `<section data-side>` was touched, so all the normal roll/damage/defense/fumble/hit-location/copy buttons act on that side. Toast buttons carry `data-side` when they must act on the other side.
- Damage rolled in a fight (incl. special/critical damage) shows "Hit <opponent>": rolls the D20 hit location and opens a sheet (location can be changed, amount editable) with an optional "Parried?" pick (defender's parry weapons via `parryWeapons`; subtracts that weapon's HP, logs it, stops if nothing gets through) and Apply − armor / Ignore armor, which reuses `ACTS.hit`. ☁ in the fight header saves every dirty side (`fightSave`). The sticky bar (`.fsticky`: HP chips + New round + the Next-roll strip, so −10 etc. is reachable from either side) shows both HP totals (tap to jump) and "New round" resets both sides' defense counts. Multi-foe fights and the battle map are still parked.
- Faster hits: in a fight, a successful weapon attack's pop-up has "Damage → Hit <opponent>" and special/critical buttons (incl. charge) go the same way (`fightStrike`): rolls the damage (`App.lastDmg`) and opens the Hit panel on the other side, showing the damage roll. Each side's Hit Locations card also has 🎯 Roll. When the attacker is mounted (`mountState`) and a humanoid target isn't, the Hit panel rolls D10+10 instead of D20 (core p.219, like Strike down); foot vs mounted stays D20.
- Pending attack: a successful weapon attack in a fight is kept in `App.pendingAtk {att, wi, tier}` until its hit is applied (or New round / fully parried). The defender's next roll pop-up (parry, dodge, anything) and the Opposed panel show the attacker's damage buttons (`pendingAtkButtons`, normal / special / critical, with `data-side` = attacker), so a crit isn't lost when the defender rolls. Attack vs parry/dodge in RQG is not an opposed roll: roll the defense with the defender's Defense card.
- Weapon/shield HP: `w.hpDmg` = HP lost (saved). `wCur`/`wBroken`/`wHPtxt`; HP shows amber when damaged, red "💥 Broken" at 0, on attack rows, parry rows and the parry pick. Tap a weapon's HP (Combat tab, fight screen, statblock) for −1/+1, lose N, Repair. The Hit panel's parry uses the weapon's current HP and has "Parrying weapon loses HP" (Bryan enters the amount from his rules).
- Passive shield: `shieldUp{on,name,ap,covers[loc keys]}` ("🛡 Shield" on the Combat tab and fight screen; AP defaults to the shield's HP, e.g. medium 12, per Bryan's rules). `locAP(o,l)` = location AP + shield bonus; used by damage application and every AP display (amber + 🛡). Lower it to parry or melee.

## Campaign home page (`campaign.json`)
The sheet opens to this page (`?char=<id>` still opens a character directly). Fields: `title, next (ISO time, shown in each device's time zone), where, expect, main (brother's character id), party [ids], recaps[{id,date,title,text}], messages[{id,from,at,text,reply?,replyAt?}]`.
- Only a device with Settings → "This is the GM's device" (`localStorage rq:gm`) sees the ✎/☁ controls; GM edits are kept as a draft until ☁. Everyone can post messages; the GM can reply and delete. The lock is in the page only: every token can still write.
- The Party view shows only `main` + `party` when set (with a "Show all" switch).
- The repo is public, so messages and recaps are public too.

## Spell library (`spells.json`)
Keyed by lowercase spell name (trailing numbers stripped). If the same name exists in more than one magic type, the extra versions are keyed `"<name> (rune)"` / `"<name> (sorcery)"`. Use `libKeyFor(name, kind)` in code.
Fields: `name, kind (spirit|rune|sorcery), points, range, duration, stackable, ritual, uses (Reusable|One-use), limits (Passive|Active), technique, runes, cults, elder, cost, page, desc, notes`.
A character's spell can carry its own detail, e.g. "Summon Elemental (Air)" or "Detect (Gold)": `libKeyFor` falls back to the library's general entry ("summon elemental (type)", "detect (substance)") without changing the library. On the Magic tab, common Rune spells (library `cults` contains "common") sit in their own folding box under the cult's own spells.
Uniform wording (from the rulebook trait lines): Range = Ranged / Touch / Self / Special (+ detail); Duration = Instant / Temporal / Permanent / Special (+ detail); Stackable = Yes/No; Ritual = Yes / Yes (enchantment). Pages look like `"333 core · 46 starter"`. Common Rune spells: `cults: "All (common Rune magic)"`, `runes: "Any cult Rune (Magic)"` (17 spells, per the core book; Bryan chose all 17).

## Copyright rules (keep these)
- The repo is public. **Never put rulebook text in the repo**: no spell write-ups, no family-history or homeland/occupation tables, no adventure text. Stats needed to play a character, page numbers and short summaries written in our own words are fine.
- Full spell text lives privately in Bryan's Obsidian vault **RuneQuest** (`D:\RuneQuest`), folder `z_spells/` with subfolders `Spirit Magic/`, `Rune Magic/`, `Sorcery/`, one note per spell named after it. The sheet's 📖 and ＋ Note buttons build `obsidian://` links to those paths.

## Rules conventions already built in
- Skill values are totals (category modifier already included, as on the premade sheets). The modifier shown per category is used only for the "All skills" untrained list.
- No experience box by default: Lore skills, Alchemy, Library Use, Customs (own homeland). Per-skill XP toggle in edit mode.
- Weapon SR = the printed total (DEX SR + SIZ SR + weapon SR).
- Damage bonus per weapon: Full (melee), Half (thrown, sling: +1D4→+1D2, +1D6→+1D3, +2D6→+1D6, +3D6→+1D6+1D3), None (bows, crossbows). Guessed from the weapon name if unset. Weapons named "Spirit Combat" use `attributes.scd` automatically.
- Encumbrance: max = average of STR and CON, no higher than STR. Dodge −1% per ENC carried up to max, −5% per point over; over max also −1 MOV and −5% to Agility, Manipulation, Stealth and weapon skills. Armor and weapons live on the Combat tab and count toward ENC from there; don't also list them under Gear.
- Rune points: non-stackable spells spend exactly their cost; cost ranges (1–3) get a picker; stackable spells can't go below base cost.
- Magic Points: editing POW moves MP max by the same amount (so extra points Bryan adds for magic items stay); a full pool stays full when the max changes (MP, Rune points, Recalculate).
- Defense card (Combat tab): first dodge or parry in a round at full skill, each later one a further −20% (one shared count per character, this device only, not saved); "New round" resets it.
- Characteristic rolls: a Difficulty strip (×1–×10, default ×5) on the Characteristics card (and companions'); the choice is kept per device (`localStorage rq:charMult`) and shown in amber when it isn't ×5.
- Resistance roll ("⚖ Resistance roll" on the Characteristics card): chance = 50 + 5 × (active − passive), the Resistance Table as a formula; active = a characteristic, current Magic Points or a typed value; passive typed in; last choice remembered per device.
- Weapon types & special damage: a special/critical attack with a character's weapon offers the matching damage in the result pop-up (`specialDamage`). Special: slash/impale = weapon dice twice + damage bonus; crush = normal + maximum damage bonus. Critical: slash/impale = 2 × weapon maximum + rolled damage bonus; crush = weapon maximum + 2 × maximum damage bonus; ignores armor. Impales note the weapon may stick. CT weapons get "cut" and "thrust" buttons; H (fist, kick) counts as crushing.
- Weapons list: "＋ From weapons list" (edit mode, Combat tab) adds a listed weapon: melee SR = character's DEX SR + SIZ SR + the weapon's SR; missiles use the rate of fire and range; links `skillRef` by name/category (Axe (1H) → "1H Axe", held javelin → "1H Spear") or else uses base % + Manipulation modifier. "⤴ Save to weapons list" stores a character's weapon (SR minus that character's DEX/SIZ SR), fetch-and-replace like the other shared files.
- Throwing axes (and rocks) are type I per the official Q&A: on a special they're stuck but do NOT do impaling double damage (`specialDamage` handles it).
- Mounted combat (core p.219): "Mount up" card at the top of the Combat tab (mount = a companion with four-legged locations or a riding-animal name; Ride skill matched by name, e.g. Ride (Bison) ↔ Molon). While mounted, `adjWeapon` caps weapon and shield skills at the Ride skill (amber + 🐎), two-handed swinging weapons are disabled, lances get "Charge damage" and "Special/Crit: charge" using the mount's damage bonus (`mountDB`, from the mount's STR+SIZ) instead of the rider's. Training: riding animal → Ride roll every round/when hurt, no active spells, won't fight; cavalry → under control; war → its attacks show on the card. "Strike down" rolls D10+10 hit location. Vasana's and Vishi's mounted lance lines now hold plain lance damage (1D10+1); the charge adds the mount's bonus.
- Fumbles: a fumbled attack, parry or dodge (buttons marked `data-cbt`, not Spirit Combat or skills) offers "Roll on Fumbles" in the result pop-up: D20 on the Fumbles table in our own short wording; 16–18 also rolls the hit location for the lost armor.
- Augment (Character tab card "✦ Augment", official corrected table p.144): roll a Rune, Passion or skill to boost another skill/passion. Success/special/critical → +20/+30/+50% (`inspired`, shown with ✦ on skills, weapons via `skillRef`, passions) and an experience check on what was rolled; Rune/Passion bonuses last until "End scene", skill augments are `once` (next roll only, "Used" clears them).
  Rune failure → "shaken" (−20% on that Rune and its Rune spells until "Meditated a day"); Rune fumble → lose 1D10% (not below 0, or 1 if it has an opposite; the opposite gains it) and "turmoil" (can't be rolled, `findRune` skips it) until "Turmoil over".
  Passion failure → `mood:{state:"despondent"}`: rollPct takes −10% off every d100 roll, banner on every tab, cleared by "Situation over" or End scene; Passion fumble → lose 1D10% and `mood:{state:"despair"}` (retreat/hide only) until "Despair over" (GM's call).
  Skill failure/fumble → −20%/−50% on the boosted ability's next roll (`once`, negative bonus shown with a red ▼).
- Session log (🎲 dice panel): `logEvent()` records every d100 and damage roll (target, crit/special/fumble ranges, dice parts), hit locations, fumbles, MP/RP spent, damage taken/healed, counters, augment outcomes, tracker changes, mount/dismount and typed notes; saved per device in `localStorage rq:journal` (last 500). Copy / Download (.txt) / Clear. Bryan shares it from playtests so the math can be checked; add a `logEvent` line to any new feature that rolls or changes state.
- Next-roll modifier (`modBar`, top of every sheet tab except Gear, the fight screen and NPC statblocks): ½, −20, −10, +10, +20, ×2 (adds stack, ½/×2 toggle), applied by `rollPct` to the final target (after Augment/encumbrance), for the next d100 roll only, then cleared. Device-only, not saved. E.g. bow at long range: augment first, then ½ (RQG rounds .5 up).
- Roll pop-ups (`#toast`) move to the top of the screen, above any open card, while a sheet is open (`body.sheetOpen`), so a Cast result shows without closing the spell card.
- Active spell reminders (Bryan chose reminders only, no automatic effects, to learn the rules): after a successful Cast (non-Instant spells, per the library's Duration), the result pop-up offers "✦ On: <caster> / <each companion> / <fight opponent>" (`spOn`). Stored on the target's file as `activeSpells[{name,pts,kind,on (companion name or ""),by,rounds,at}]`; `rounds` = 10 for Temporal spirit magic (2 min), 75 for Temporal Rune magic (15 min), null otherwise (sorcery, Special, Permanent). Shown as the "✦ Active" strip on every tab, the statblock and fight sides; tap for −/+ round, End, End all, New round. New round (Defense card, fight bar, the panel) ticks them (`tickSpells`) and drops expired ones with a notice and a log line.
- Opposed rolls & spirit combat: `tierFor(r,t)` (same levels as rollPct) and `opposed(r1,t1,r2,t2)`: per the official Chaosium Q&A (p.142-144 corrections) only the success level counts: higher level wins, same level (incl. both failing) → tie, nothing happens. Abilities above 100% (`over100`): the highest participant's excess comes off both sides (themselves included) before the levels are worked out. "👻 Spirit combat" (Combat tab, next to ⚔ Fight screen) opens a panel: the character's Spirit Combat % (from the Spirit Combat weapon via `adjWeapon`) and damage (`attributes.scd`) vs a typed opponent (name, %, MP, damage, spirit armor; `App.spc` in `localStorage rq:spc`). Each Round: opposed roll, winner's damage − loser's spirit armor off the loser's MP (the character's real `mpCur`, saved). 0 MP = unconscious, rounds stop. Round history in the panel and the log. "New spirit combat" resets the opponent's MP and history. Bryan's solo adventure (Dangerford, Resurrection) gave the opposed-roll wording.
- "⚖ Opposed" on every d100 pop-up (`oppOpen`/`oppRoll`, `App.lastRoll`): keeps the character's roll (with all bonuses), takes the other side's % (remembered: `rq:oppName`, `rq:oppPct`) and either a typed roll or rolls it, shows the winner by the opposed rules and logs it. Applies the over-100% rule (the roll's level is re-read against the lowered %). In fight-screen attack vs parry/dodge the over-100% rule is still manual (Next-roll −N on both rolls; p.201: attacker capped at 100, the excess off the defense).
- d100 results: critical ≤ 1/20, special ≤ 1/5, 01–05 always succeeds, 96–00 always fails, fumble = top 1/20 of the failure range.
- "Recalculate from characteristics" fills HP, MP, damage bonus, spirit combat damage, healing rate, strike ranks, and human hit-location HP (verified against the premades; one premade, Yanioth, has a misprint).

## Working with Bryan
- He's learning RQG and likes to understand the why, so explain briefly when fixing things.
- Premade-character checks: compare his entry against screenshots of the two printed pages and list every difference before fixing. Common slips: weapon SR not totaled, missing Attacks-table lines (incl. Spirit Combat), Lore/Customs skills missing the category modifier, base damage missing a "+1".
- Test changes at phone width (390 px) before pushing.

## Ideas parked for later
- **Automatic spell effects** (Dec 2026): Bryan chose reminders only for now. If wanted later: a short list of common combat spells (Mobility, Bladesharp, Protection, Strength, Demoralize, Fanaticism…) whose effects apply while active, checked against his spell notes.
- **Simple battle map** (Bryan, Dec 2026): a plain grid on a white or tan background with colored dots for the characters and the enemies, moved by tapping/dragging. Open questions: shared between both phones (saved to GitHub like campaign.json, so the other phone needs ↻ or a poll to see moves; no true live sync on GitHub Pages) or GM-only and screen-shared on Discord; whether only the GM moves tokens. Pairs naturally with the strike rank tracker (same token list).
- **Strike rank tracker:** a GM-only view on Bryan's device, with a round counter, a 1–12 strike rank strip, and quick name-only tokens for foes. Could also hold a **combat results helper**: pick the attack result and the parry/dodge result, see the outcome. Write it in our own short wording, never the book's Attack & Parry / Dodge Results text (public repo). Bryan keeps the full tables privately in Obsidian.
- **Core-rulebook D100 Fumbles table** (Bryan, Dec 2026): keep the Starter Set D20 table for now; switch to the core D100 table (in our own short wording, separate attack/parry results, sheet rolls the extra dice) after more sessions.
- **Characteristics roller** for creating characters from scratch (after the premades).
- **Starter-mode switch** to hide advanced rules. Decided against for now; they'll just ignore those rules early on.
- **Worn / Carried checkboxes** for armor and gear. Decided against for now.
