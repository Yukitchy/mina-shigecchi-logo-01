#!/bin/zsh
# 1案をcodex(ChatGPT画像生成)で描く: tools/gen.sh <番号> [追加指示]。案の中身は tools/concepts.tsv（3列目が「-」ならアイコンのみ案）
cd ~/mina-shigecchi-logo-01
n=$1; line=$(grep "^$n	" tools/concepts.tsv); word=$(echo $line|cut -f3); desc=$(echo $line|cut -f4)
CH="THE MASCOT (when the design uses it): an ORIGINAL tiny helper character, about thumb-sized, with a simple round bean-shaped body, short stubby arms and legs, two dot eyes, and one small green sprout leaf on its head (a 'harvest' hint). It is small but very strong and hard-working, and the point token it handles is BIG compared to its body. It must NOT resemble any existing anime, manga, game or brand character: no insect or bee features, no antennae, no stripes, no cross-shaped eyes."
if [ "$word" = "-" ]; then
LAY="Layout (two separate groups with lots of white space between them):
- TOP group: the mark alone, large and centered (app-icon size feeling). NO text at all.
- BOTTOM group, centered: the same mark simplified so it still reads at 16px (favicon version), no text."
else
LAY="Layout (two separate groups with lots of white space between them):
- TOP group: a horizontal logo lockup = the mark on the left and the wordmark on the right, in one line. The wordmark text must be exactly: $word  (correct characters, no extra or missing strokes, no other text).
- BOTTOM group, centered: the same mark alone, simplified so it still reads at 16px (favicon version), no text."
fi
P="BRIEF: You are designing a logo for 'しげっち' (Shigecchi), a new Japanese service that automates poikatsu (ポイ活 = collecting reward points from shopping, apps and campaigns) for its user. The name is a nickname for a tiny diligent buddy who collects points bit by bit for you, day after day. It should feel exciting like gold coins piling up, friendly and loyal like a partner, but tidy and trustworthy (not cheap, not spammy, not gambling). Flat vector style, clean shapes, no gradients, no photo, no 3D, no drop shadows, no glossy AI-illustration look.
$CH
TASK: Use your built-in image generation tool to create ONE landscape image (pure white background, not transparent) and save it as gen/$n.png.
$LAY
No other text anywhere: no taglines, no labels, no captions, no numbers.
DESIGN: $desc
$2"
codex exec --skip-git-repo-check --sandbox workspace-write "$P" > gen/$n.log 2>&1
ls -la gen/$n.png
