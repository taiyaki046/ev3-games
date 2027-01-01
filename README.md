# EV3 games: PaddleBrick, Stack and Ball Game

[日本語](README.ja.md)

Three home-made games for the LEGO® MINDSTORMS® EV3 brick. They need only its screen and buttons.

| PaddleBrick | Stack | Ball Game |
|---|---|---|
| ![PaddleBrick: the title and a match](pictures/paddlebrick.png) | ![Stack: the title and a game](pictures/stack.png) | ![Ball Game: the title and a game](pictures/ball-game.png) |
| A match with a ball and paddles, and a wall to break | Stop the moving block and build a high tower | Keep the flying balls in play with your bar |

These games are unofficial. The LEGO Group does not sponsor, authorize or endorse them.

## Play from an SD card

You do not need the EV3 software for this.

1. Download `ev3-games-1.0-sd-card.zip` from [Releases](https://github.com/taiyaki046/ev3-games/releases/latest), and unpack it.
2. Copy the three folders in it (`PaddleBrick0_10`, `Stack1_6` and `BallGame3_0`) to the top of a microSD card. Use a FAT32 card of up to 32 GB.
3. Turn the brick off, put the card in, and turn it on.
4. On the brick's second tab (files), open `SD_Card` and the folder of a game, choose the item with the ▷ (`PaddleBrick`, `stack` or `main`), and press the centre button.

Press the Back button to leave a game. Settings and scores are kept in the game's own folder.

## Play or change them with the EV3 software

Download the `.ev3` file of a game from [Releases](https://github.com/taiyaki046/ev3-games/releases/latest), and open it in the LEGO® MINDSTORMS® EV3 software for computers. Keep the file's name: it becomes the name of the game's folder. Connect the brick, open the program below, and choose "Download and Run".

| Project | Program to start |
|---|---|
| `PaddleBrick0_10.ev3` | `PaddleBrick` |
| `Stack1_6.ev3` | `stack` |
| `BallGame3_0.ev3` | `main` |

EV3 Classroom cannot open them.

## How to play

In every game, up and down choose, left and right change a value, and the centre button confirms.

### PaddleBrick

- "Play" lets you choose `Game<1>` (a match against the computer) or `Game<2>` (break the wall), the level, and the score that ends a match.
- Move your paddle with up and down. The centre button pauses.
- "Replay" shows the matches you finished again.
- "Settings", "Sound" changes the sound of the paddles.
- "Settings", "Mode" changes how you move: buttons, a motor (port D; turn it by hand, and **at the end of its range it turns back by itself**), automatic, or a colour sensor (port 1; by brightness).
- "Share" is not made yet. It goes back to the title.

### Stack

- The centre button stops the moving block and stacks it. What sticks out is cut off, so the tower gets thinner.
- The game ends when a block misses the tower. The best 15 scores are kept.

### Ball Game

- The first time, choose a number (User ID) to keep your scores under. Up and down change a digit, left and right choose it, and **holding the centre button for a second** confirms. The number is kept in the game's own folder.
- Two balls come at you. One you catch gives points, and one you miss costs HP. "hard" is faster than "normal".
- The centre button opens the menu during a game, and starts again on the "GAME OVER" screen.
- At first the bar moves by itself. To play yourself, set "mode" to `button` in "Settings", and use up and down.
- With a motor (port D), an ultrasonic sensor (port 4) or a gyro sensor (port 3) connected at the start, you can use that instead. Choose "port scan" after connecting another one. **A motor on port D turns by itself at the start and at "port scan", to find out if it is there. During a game, it turns back by itself at the end of its range.**
- Two bricks can send scores to each other with colour sensors (port 4) held face to face. They send the User ID number too. This part has not been tested in this version.
- The volume starts at 0%. Raise "Volume" to hear the sounds.
- The volume, the number and the scores are kept. "mode" and "speed" go back to the start values each time.
- **Leave port 1, port 2 and port A empty.** The program also has a part for another machine of the author's (one that gives out hand sanitizer), which can move a motor connected there.

The game shows one line in Japanese on the User ID screen: "Set a user ID to keep your scores!"

## What you need

- A LEGO® MINDSTORMS® EV3 brick with the official firmware (tested with 1.10E)
- A microSD card, or the EV3 software
- Motors and sensors are optional

They were tested with the official firmware 1.10E running on a computer. Not all of this version has been tested on a real brick.

## What is in this repository

| Folder | What it holds |
|---|---|
| `sd-card` | The programs, ready to play, with their sounds and pictures. The EV3 software compiled them from `projects` |
| `projects` | The original projects (`.ev3`), saved by the EV3 software |
| `sources` | The program that made some of the sounds and pictures (Python) |
| `SHA256SUMS` | The SHA-256 of every file |

## Terms

You may play, share and change the games for non-commercial purposes. When you share them, name the author (taiyaki046), and say so if you changed them. See [LICENSE.txt](LICENSE.txt). Some sounds and pictures have their own license (GPL).

LEGO® and MINDSTORMS® are trademarks of the LEGO Group.
