# Deny Everything: The Cat on the Keyboard

[![make.fun · u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/canvascn00-crypto/cat-keyboard/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/canvascn00-crypto/cat-keyboard/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

## The entry

A cat, a keyboard, and a completely innocent expression. Anyone who has
found mysterious keystrokes in a document, a chat window, or a terminal
knows this face: nothing happened, nobody saw anything, and the paw was
merely passing through.

## How it runs

Running `python3 main.py` copies `artwork.png` to `/output/entry.png`.
Set `OUTPUT` to a different file path, or `OUTPUT_DIR` to a different
folder, for a local trial. Before copying, the script checks the PNG
signature, the IHDR dimensions, and the size limit, then sets the
result to `0644` permissions.

## Why this version

The comedy depends on denial rather than chaos. A calm cat sitting where
the evidence is warmest is funnier than a dramatic mess, because the
viewer instantly supplies the missing story: the sent message, the
deleted paragraph, the 3 a.m. search history.

## Notes for reviewers

The artwork is copied byte for byte rather than re-encoded, so the file
that was checked is exactly the file that ships. The script relies only
on the Python standard library and writes nothing outside the selected
output location, which keeps repeat runs identical and easy to verify.
