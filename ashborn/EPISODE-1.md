# ASHBORN, Episode 1: The Hunt (finished)

This is the finished standard. Every later episode uses the same engine, people, dragon rules, grade, lightning, destruction and sound mix. Where an older note disagrees with this file, this file wins.

Film: 1080 by 1920, 24 frames a second, 2 minutes 58 seconds, no captions, music well under the voice.

## Owner's rules, in the order they were given

- Made in Three.js, all code, at the highest graphics possible. No AI video. One episode at a time.
- Ezra's scarred eye (his left, picture right) never opens.
- Dragons are a dragon crossed with a biblical angel: six feathered wings, wheels within wheels, eyes everywhere. Pitch black and bone white only, with white fire. Scarier is better. No orange or gold on them.
- Ezra is half dragon, like his brother. He has a hybrid dragon form and, eventually, a true dragon form. Neither has been shown yet.
- Much heavier foliage, ruins, broken buildings, dead dragons, birds and background life.
- Darker grade, with faces still readable.
- Fights are choreographed beat by beat: attack, dodge, counter, impact, reaction. Every action means something. Flips, leaps, twists and big reactions.
- Impact frames look like Conqueror's Haki clashes in One Piece: dark air, a white-hot core, black and crimson lightning that lives inside the scene, crawls the ground and casts light. Never a flat flash over the screen and never a black-and-white inversion.
- Every character and every background moves in every shot.
- Destruction happens on screen in real time. A dragon hits a building and we watch it break, topple and fall stone by stone.
- Flesh out the story in every episode.
- Music follows the feeling of the scene: an epic JRPG battle theme in fights, somber and tender pieces for loss. Keep it well under the voice. Sound effects must be very good.
- No captions.

## What the audience knows now

- The dragons burned the world. The kingdom built the Order to kill them. The Order made a deal instead, and takes children up the mountain. Nobody comes back down.
- Five Holy Knights are left in the field out of three hundred: Ezra, Captain Amara, Jin, Sera and Tariq.
- Dragon fire does not hurt Ezra. The dragon knelt to him, shaking, and he killed it anyway.
- Amara asked how long the fire had not hurt him, looking at his scar. She already knows something.
- A voice laughed out of the dead dragon. Ezra has not heard it in eleven years, since the night he got the scar.

Not told yet: who the voice is, why the dragon knelt, what Amara knows, that the brothers are half dragon.

## What carries into Episode 2

- Place: the hills above Harrow. Harrow is the town below them. The mountain with the castle stands on the horizon.
- Ezra's sword was left in the dragon's skull.
- Tariq was driven into the ground up to his chest, so he fights hurt.
- Jin was thrown by the dragon's head and is not joking any more.
- All five are ash-stained. The Harrow Seraph is dead on the hill.

## The Harrow Seraph

"The hill that breathed." It slept under the hill with trees on its back. Bone-white cracked skull, black scaled body, spiked wheels turning round its head, six black feathered wings, eyes set in the wheels and neck, curved rib-like horns. White fire, colder in colour than the sky. Weak point: the top of the skull.

## The look, in numbers

- Camera lens 40 to 54 degrees for people, up to 70 for the dragon. Each shot has its own move and a small hand-held drift. Motion blur is half a frame.
- Key light: low sun '#ffd9b4', strength 4.4, from behind for fights, from the front or side for talk. Sky light '#a9bfd2' over '#3a3630'.
- Grade: saturation 1.04, contrast 1.24, blacks lifted to '#05070a', highlights '#f8fbff', vignette 0.26 to 0.40, grain 0.022, bloom about 0.15.
- Contact shading reads the surface four pixels apart. Closer than that puts faint stripes on faces.
- The flurry rule: no more than one cut every five frames, or it reads as flicker.

## The sound, in numbers

- Voice 0.17 loudness. Music is 0.42 of its first mix and drops a further 60 percent under speech. Effects drop 68 percent under speech.
- Silence lands just before the biggest blows.
- Music pieces, all in D minor: lament (opening), elegy (the burned town), dread (the walk), battle, awe (the kneeling), after (the ending).
- Delivered at about -13 LUFS with peaks under -1.5 dB.

## Shots that set the standard

Walk past the ruined tower. The ash man's hand. The town burning as its tower falls. The Order's line of ember eyes. The children walking up the mountain. The hill opening its eye. The rise, with the tower breaking. Jin's eleven cuts. Ezra blocking the blast with his sword. The head going through the tower. The fire levelling the houses. The kneeling. The sword in the skull.

## How to render it again

1. Unpack `code/episode-1-engine.txt` (the command is at its top). Run `npm i three@0.188 playwright-core` in `eng`.
2. Trees, rocks and ground are free Poly Haven scans (CC0) from `zuujis-cc0/polyhaven-*` on GitHub. `prep.py`, `fir.py` and `tex.sh` cut them down for the engine.
3. `film.sh` renders every frame with four workers and picks up where it stopped. `snd.py` mixes the sound. `finish.py` joins frames and sound.
4. Speed without a graphics card: about 15 to 20 finished frames a minute.

## The script as spoken

- 0:00.0 Ezra: In this world,
- 0:01.0 Ezra: you don't track a dragon by its footprints.
- 0:03.3 Ezra: You track it by the ash.
- 0:05.1 Ezra: If it's still warm,
- 0:06.2 Ezra: you're close.
- 0:07.3 Ezra: I put my hand in it.
- 0:08.6 Ezra: It was warm.
- 0:09.7 Ezra: Then the ash grabbed my hand back.
- 0:12.1 Ezra: There was a man in there.
- 0:13.4 Ezra: What was left of one.
- 0:14.7 Ezra: He pulled me down till I was right next to his face, and he said,
- 0:18.2 The ash man: Stop looking for it. It's looking for you.
- 0:22.5 Ezra: Then he fell apart.
- 0:24.4 Ezra: There's five of us out here.
- 0:26.2 Ezra: We're Holy Knights.
- 0:27.4 Ezra: There used to be three hundred.
- 0:29.2 Ezra: The dragons burned the world down before I could hold a sword.
- 0:32.3 Ezra: So the kingdom built the Order to kill them.
- 0:34.4 Ezra: The Order made a deal instead.
- 0:36.4 Ezra: Now they come to your village, and they take the children, and they walk them up the mountain.
- 0:40.6 Ezra: Nobody comes back down.
- 0:42.3 Ezra: We were the ones who said no.
- 0:43.9 Ezra: That's why there's five of us.
- 0:45.6 Ezra: Somebody reported a dragon in the hills above Harrow, so they sent us to kill it.
- 0:49.6 Ezra: That's the job.
- 0:50.9 Ezra: Jin's been telling jokes for three days.
- 0:53.1 Ezra: He stopped about an hour ago.
- 0:54.7 Jin: What'd he mean, looking for you?
- 0:58.2 Ezra: I said dying people say all kinds of things.
- 1:00.7 Ezra: I kept walking.
- 1:01.9 Ezra: Captain Amara didn't say anything.
- 1:03.7 Ezra: She just moved up, so she was standing between me and the hill.
- 1:06.9 Ezra: Here's what was bothering me.
- 1:08.2 Ezra: Dragons are loud.
- 1:09.7 Ezra: You can hear the wings from a mile off.
- 1:11.8 Ezra: We'd been in those hills three days, and we hadn't even heard a bird.
- 1:15.9 Ezra: Then Sera stopped.
- 1:17.2 Ezra: She's the youngest, and she hears things we don't.
- 1:19.6 Ezra: She got down and put her hand flat on the grass.
- 1:22.4 Sera: It's breathing.
- 1:24.1 Ezra: Where?
- 1:25.0 Sera: We're standing on it.
- 1:27.5 Ezra: And the hill opened its eye.
- 1:30.8 Ezra: It stood up with the trees still on its back.
- 1:34.9 Ezra: Tariq's the strongest man I've ever met.
- 1:37.0 Ezra: It put one claw on his shield, and he went into the ground up to his chest.
- 1:40.5 Ezra: Jin cut it eleven times before it even turned its head.
- 1:43.2 Amara: Ezra! Fall back!
- 1:45.2 Ezra: The captain's yelling at me to fall back.
- 1:46.8 Ezra: I don't do that.
- 1:47.7 Ezra: I'm not being brave.
- 1:48.8 Ezra: There's somebody I have to kill, and it isn't this thing, so I can't die here.
- 1:52.6 Ezra: I went up its neck.
- 1:53.6 Ezra: It threw me off, and I'm falling right past its face, and it opened its mouth, and I saw the fire coming.
- 1:57.8 Ezra: It hit me. All of it.
- 1:59.9 Sera: (Sera screams his name)
- 2:00.6 Ezra: I could hear Sera screaming my name.
- 2:03.2 Ezra: It didn't hurt.
- 2:04.9 Ezra: I was standing in the middle of it, and it felt like somebody putting a coat round my shoulders.
- 2:09.5 Ezra: Then it stopped.
- 2:10.5 Ezra: The dragon shut its mouth.
- 2:12.0 Ezra: It's the size of a cathedral, and it put its head down on the ground in front of my boots, and it was shaking.
- 2:17.5 Ezra: It was kneeling.
- 2:19.1 Ezra: Nobody moved.
- 2:20.0 Ezra: They were all looking at me.
- 2:22.0 Ezra: So I killed it.
- 2:24.3 Ezra: Jin's not joking any more.
- 2:25.8 Jin: Ezra. What was that?
- 2:28.4 Ezra: It's dead.
- 2:29.0 Ezra: Can we go?
- 2:29.9 Ezra: The captain got hold of my arm.
- 2:31.5 Ezra: She wasn't looking at my face.
- 2:33.1 Ezra: She was looking at my scar.
- 2:34.6 Amara: How long has the fire not hurt you?
- 2:37.9 Ezra: I never told her it didn't hurt.
- 2:40.1 Malachi: (Malachi laughs)
- 2:41.4 Ezra: Then the dragon started laughing.
- 2:43.2 Ezra: My sword's still in it.
- 2:44.4 Ezra: Its mouth isn't even moving.
- 2:45.9 Ezra: And I know that laugh.
- 2:47.3 Ezra: I haven't heard it in eleven years, not since the night I got this scar.
- 2:51.9 Malachi: You got tall, little brother.
