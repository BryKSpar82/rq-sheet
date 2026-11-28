# RuneQuest Phone Sheet

A phone-friendly RuneQuest character sheet that lives on GitHub Pages. Each character is a small file in the `characters/` folder, so everyone in the group can see everyone's sheet and the GM gets a party view.

## What's in here

| File | What it is |
|---|---|
| `index.html` | The whole sheet (one page) |
| `characters/*.json` | One file per character (two examples included; delete them when you've made your own) |
| `manifest.webmanifest`, `icon*.png`, `icon.svg` | Let you "Add to Home Screen" so it opens like an app |

## Setup (one time, ~10 minutes)

1. **Create the repo.** On github.com, click **New repository**, name it something like `rq-sheet`, set it to **Public**, and create it.
2. **Upload the files.** In the new repo click **Add file → Upload files** and drag in everything from this folder, *including the `characters` folder*. Click **Commit changes**.
3. **Turn on Pages.** Go to **Settings → Pages**. Under *Build and deployment*, pick **Deploy from a branch**, branch **main**, folder **/ (root)**, then **Save**. After a minute your sheet is live at
   `https://YOUR-USERNAME.github.io/rq-sheet/`
4. **Open it on your phone.** The sheet works out which repo it's in on its own, so it should list the characters right away (read-only for now).

## Letting the sheet save (access token)

To save from the phone, the sheet needs a token that's allowed to write to this one repo.

1. On GitHub: your avatar → **Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token**.
2. Name it (e.g. "RQ sheet – phone"), choose an expiration (up to a year).
3. **Repository access:** *Only select repositories* → pick `rq-sheet`.
4. **Permissions → Repository permissions → Contents:** **Read and write**. Leave everything else alone.
5. Generate, copy the token (starts with `github_pat_`).
6. On the sheet: tap the character name → **⚙ Settings** → paste it into **Access token** → **Save settings**.

The token is kept only on that phone. It can only change files in this one repo.

**For your brother**, either:
- **Easiest:** make a second token the same way and send it to him privately (DM, not the group channel). He pastes it into his Settings.
- **Or:** he makes a free GitHub account, you add him under the repo's **Settings → Collaborators**, and he makes his own token.

## Using it

- **Switch characters / Party view / New character:** tap the name at the top.
- **Roll:** tap any characteristic (×5), skill, rune, passion, or weapon %. The result shows the success level (critical / special / success / failure / fumble). **Copy** puts a Discord-ready line on your clipboard.
- **Damage:** Combat tab → tap a body part → type the damage → **Apply − armor**. Total HP updates automatically. 🎯 rolls a random hit location.
- **Companions & mounts:** the Companion tab appears when a character has one (or in edit mode, where you can add one). Each companion has its own characteristics, attacks, armor and hit locations (four-legged table by default), and shows in the Party view.
- **Trackers:** Magic Points, Rune Points, and general damage have − / + buttons that are always active.
- **Editing:** tap ✎ to edit anything (add skills, weapons, spells, cults, gear). Rune pairs stay at 100 automatically.
- **Recalculate:** in edit mode, the Attributes card can fill in HP, MP, damage bonus, spirit combat damage, healing rate, strike ranks and hit-location HP from the characteristics. Double-check them against the rulebook.
- **Saving:** changes are kept on the phone as you go (an orange dot on ☁ means "not on GitHub yet"). Tap ☁ to save to GitHub. It may take a minute for others to see it. They can tap ↻ in the Party view.
- **Add to Home Screen:** iPhone: Safari → Share → *Add to Home Screen*. Android: Chrome → ⋮ → *Add to Home screen*.

## Good to know

- The repo is public, so anyone with the link could *view* the sheets (not edit them).
- If you both edit the same character at once, the last save wins. Normally each person only saves their own character.
- Without a token, ☁ opens **Export**, so you can copy the character data and paste it in Discord.
- Opening `index.html` straight from your computer (not from GitHub) runs it in demo mode with the example characters.
