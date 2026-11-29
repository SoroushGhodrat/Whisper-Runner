# Whisper Runner

A small desktop app that transcribes audio with [OpenAI Whisper](https://github.com/openai/whisper) and shows you what's happening while it works: live progress, time left, and the transcript appearing line by line.

It's plain Python with nothing to build: on Windows you double-click it.

![Whisper Runner transcribing a podcast: progress, time left, speed and the live transcript](docs/screenshot.png)

## Features

- **Live progress.** Percentage, a progress bar, elapsed time, time left, when it will finish, speed, and how much CPU and memory Whisper is using.
- **Live transcript.** Text appears as Whisper produces it. When it's done, the transcript is saved as a `.txt` file next to the audio and shown in the app, ready to copy.
- **Picks a model for your computer.** The app checks your CPU, memory and graphics card, and suggests the Whisper model that fits. You can always choose another one.
- **GPU or CPU, your choice.** With a usable NVIDIA card, Whisper runs on the GPU, and you can switch it to the CPU, for example to keep the card free or to run a model that doesn't fit in its memory.
- **Checks what's installed, and fixes it in one click.** The Requirements section compares your Python, Whisper, PyTorch and FFmpeg with the latest versions and gives you the exact command to install or update each one, for your operating system. Click **Update** or **Install** to run the command in a terminal, or click the command to copy it. The **ⓘ** next to each one explains what it is and why Whisper needs it.
- **Works with phone recordings.** Samsung and iPhone formats are supported, along with the usual audio and video files.
- **Drag and drop** (optional). Drop a file onto the window to open it.
- **Windows, macOS and Linux.** It's built for Windows 11 first, and also runs on macOS and Linux.

## What you need

| | |
|---|---|
| **Python** | 3.9 or newer, 64-bit |
| **Whisper** | the `openai-whisper` package, which installs PyTorch |
| **FFmpeg** | Whisper uses it to read audio files |
| **Tkinter** | comes with Python on Windows and macOS; a separate package on some Linux distributions |
| **tkinterdnd2** | optional, for drag and drop |

Once the app is running, the **Requirements** section tells you if anything is missing or out of date and gives you the command to fix it.

## Installation

Download the repository as a ZIP (**Code → Download ZIP** on GitHub) and unzip it, or clone it. Keep `WhisperRunner.pyw` and the `whisper_runner` folder next to each other: the `.pyw` file only starts the app in that folder.

```bash
git clone https://github.com/SoroushGhodrat/Whisper-Runner.git
```

Then follow the steps for your system.

### Windows

```powershell
winget install -e --id Python.Python.3.12
winget install -e --id Gyan.FFmpeg
python -m pip install -U openai-whisper
python -m pip install -U tkinterdnd2      # optional: drag and drop
```

Double-click `WhisperRunner.pyw` to start it. You can also drag an audio file onto the `.pyw` file's icon to open the app with that file.

**NVIDIA graphics card?** The standard PyTorch install on Windows can only use the CPU. To let Whisper use your graphics card, which is much faster, you need the CUDA build of PyTorch. The easiest way is to start the app and click **Install CUDA build** on the torch line in **Requirements**. The app reads which CUDA version your graphics driver supports (`nvidia-smi` shows it as "CUDA Version") and picks the newest PyTorch built for it. To do it by hand, use the PyTorch index for that CUDA version, for example `cu132` for CUDA 13.2:

```powershell
python -m pip install --force-reinstall torch --index-url https://download.pytorch.org/whl/cu132
```

Avoid `pip install -U torch` afterwards: it replaces the CUDA build with the CPU-only build. The app's Requirements section always shows an update command that keeps the build you have.

### macOS

Install [Homebrew](https://brew.sh) if you don't have it, then:

```bash
brew install python python-tk ffmpeg
python3 -m pip install -U openai-whisper
python3 -m pip install -U tkinterdnd2     # optional: drag and drop
python3 WhisperRunner.pyw
```

Whisper runs on the CPU on Macs, including Apple silicon.

### Linux

Ubuntu and Debian (on Fedora, Arch or openSUSE use `dnf`, `pacman` or `zypper`):

```bash
sudo apt install python3-tk python3-venv ffmpeg pciutils
python3 -m venv ~/whisper-env
source ~/whisper-env/bin/activate
pip install -U openai-whisper
pip install -U tkinterdnd2                # optional: drag and drop
python3 WhisperRunner.pyw
```

The virtual environment is there because recent Ubuntu and Debian releases don't allow `pip install` into the system Python. Start the app from the activated environment so it finds Whisper.

On Linux, the standard PyTorch install already supports NVIDIA graphics cards. On Fedora, FFmpeg comes from [RPM Fusion](https://rpmfusion.org), so enable that first.

## How to use it

1. **Choose a file.** Click **Choose file**, or drop a file onto the window.
2. **Pick a model.** The suggested one is selected for you; see [Choosing a model](#choosing-a-model). With an NVIDIA card that Whisper can use, **Run on** chooses between the GPU and the CPU.
3. **Pick the spoken language** of the recording, or leave it on **Auto** to let Whisper detect it from the first 30 seconds.
4. Click **Start transcribing**.

Click **Pause** to stop Whisper where it is, and **Resume** to carry on from the same point. The model stays loaded while paused, so keep the app open: closing it stops the run.

The app's own interface is available in English, Norwegian (Bokmål), Swedish, Danish, German, Spanish, French, Polish, Ukrainian and Farsi (Persian, written right to left). Switch with the language button in the top-right corner of the window; the change applies right away, even during a run, and is remembered next time. On first start the app uses your system's language if it's one of these, and English otherwise. This only changes the app's text, not the language Whisper transcribes in.

**New versions.** Each time the app starts, it checks GitHub for a newer release. When there is one, a banner across the top says so: **What's new** opens the release notes, **Skip this version** stops the reminder for that version, and **✕** hides the banner until the next start. **Update available** at the top of the window stays, and **About** shows which version you have. The app never downloads updates itself.

The transcript is saved as `<audio name>.txt` in the same folder as the audio file. Use **Copy** to copy it, or **Open folder** to see the file. The **Log** tab shows Whisper's own output, which helps if something goes wrong.

Each model is downloaded once. The line under the model tabs tells you whether the selected model is installed. If it isn't, click **Download** next to it. The app never downloads anything on its own: if you start with a model that isn't installed, it tells you and waits for you to decide. While a model downloads, the progress bar turns purple and shows the size and speed, and **Cancel** stops it. The app checks there's enough disk space first, and verifies the file's checksum when it's done.

### Installing and updating from the app

Each line in **Requirements** shows the installed and the latest version. When something is missing or out of date, its button runs the command for you:

- **Windows:** a PowerShell window opens and runs it. Python packages go to the Python that runs the app.
- **macOS:** Terminal opens and runs it.
- **Linux:** your terminal opens (GNOME Terminal, Konsole, Xfce Terminal, xterm and others) and runs it, so you can type your password for `sudo`.

If no terminal can be opened, the command is copied instead. The app checks versions when it starts, so after a command has finished, click **Restart app** (it appears under the list) to check again. Restarting keeps your chosen file, and it waits until a transcription or model download is done. On Windows the restarted app also finds programs that were just installed, such as FFmpeg from winget.

## Choosing a model

Bigger models are more accurate but slower and need more memory.

| Model | Download | Memory needed | Notes |
|---|---|---|---|
| `tiny` | 72 MB | ~1 GB | Fastest, least accurate |
| `base` | 139 MB | ~1 GB | |
| `small` | 461 MB | ~2 GB | A good default on a CPU |
| `medium` | 1.4 GB | ~5 GB | |
| `turbo` | 1.5 GB | ~6 GB | Close to `large-v3` quality, much faster |
| `large-v3` | 2.9 GB | ~10 GB | Most accurate |

The app suggests a model based on your computer:

- **With a usable NVIDIA graphics card:** `large-v3` from 11 GB of graphics memory, `turbo` from 6 GB, `medium` from 5 GB, `small` from 2 GB.
- **CPU only:** `small` with at least 16 GB of RAM and 8 CPU threads, `base` with 8 GB of RAM, otherwise `tiny`.

On a CPU, larger models can take longer than the recording itself. If you choose a model yourself, the app keeps your choice and shows "Selected manually" next to the suggestion.

**GPU or CPU.** When Whisper can use your NVIDIA card, a **Run on** switch appears above the models, showing how much graphics memory the card has. The suggestion follows the switch, and the app remembers your choice. The CPU is slower but uses the computer's memory, so it can run models that don't fit on a small card. If you start a model that needs more graphics memory than your card has, the app asks first whether to run it on the CPU instead.

## Supported files

- **Samsung:** `.m4a`, `.3ga`, `.amr`, `.3gp`
- **iPhone:** `.m4a`, `.qta`, `.mov`
- **Other:** `.mp3`, `.wav`, `.flac`, `.ogg`, `.opus`, `.wma`, `.aiff`, `.m4b`, `.webm`, `.mkv`, `.mp4`

Any other format FFmpeg can read should work too: choose **All files** in the file dialog.

## Troubleshooting

**"Can't open this file" for a recording on my phone.**
Files on a phone connected by USB can't be opened directly. Copy the file to your computer first, then open the copy.

**I have an NVIDIA card, but the app says "CPU only".**
Your PyTorch install can't use the card. On Windows, that usually means the CPU-only build is installed: click **Install CUDA build** on the torch line in **Requirements**, then **Restart app** when it's done (see also [Windows](#windows)). If it still says CPU only, update the NVIDIA driver. On Linux, check that the NVIDIA driver is installed and working (`nvidia-smi`). The **Your system** section explains what it found.

**"The graphics card ran out of memory."**
The model is too big for your card's memory. Choose a smaller model, or set **Run on** to **CPU**.

**Whisper fails straight away.**
Open the **Log** tab. A missing FFmpeg is the most common cause: check the **Requirements** section and run the command it shows.

**Linux: `ModuleNotFoundError: No module named 'tkinter'`.**
Install Tkinter with your package manager, for example `sudo apt install python3-tk`.

**macOS: the window doesn't open, or Python reports a Tk error.**
Homebrew's Python needs `brew install python-tk`.

**Drag and drop doesn't work.**
Install `tkinterdnd2` (see Installation) and restart the app. The **Requirements** section shows whether it's installed.

## How it works

The app runs the Whisper command-line tool in the background:

```
python -m whisper <file> --model <model> --output_format txt --output_dir <file's folder> [--language <code>] [--device cuda|cpu]
```

It reads Whisper's output as it comes. Each line has a timestamp, which the app divides by the audio length (from `ffprobe`) to work out the progress and the time left. Cancel stops Whisper and everything it started. Pause freezes the Whisper process (on macOS and Linux, its process group) and Resume lets it continue, so the transcript is the same as an uninterrupted run.

The interface is plain Tkinter, with rounded shapes drawn on canvases. On Windows the app adapts to each monitor's display scaling, including when you move the window between screens.

## Contributing

Issues and pull requests are welcome. The app deliberately has no build step and no required packages beyond Whisper. Please keep it that way, and keep it working on Windows, macOS and Linux.

The code is in the `whisper_runner` package:

| | |
|---|---|
| `main.py` | starts the app |
| `app.py` | puts the panels together, keeps the state, runs Whisper and model downloads |
| `ui/` | the panels: header, file picker, model and language selectors, run controls, progress, transcript, session panel, About and info dialogs |
| `widgets/` | the drawn building blocks: buttons, tabs, cards, progress bar, dropdown, flags… |
| `transcriber.py` | one Whisper run: the command, reading its output, pausing and stopping |
| `requirements.py`, `system.py`, `updates.py` | the Requirements check, the hardware check, the check for a newer app release |
| `i18n/` | interface languages; `messages.py` holds all text and translations |
| `config.py`, `theme.py` | constants, colors, fonts and display scaling |
| `models.py`, `platform_utils.py`, `util.py`, `window.py` | model downloads, OS specifics, helpers, window setup |
| `settings.py`, `dnd.py` | saved choices, optional drag and drop |

Each panel in `ui/` builds and owns its part of the window and has a few methods to update it, such as `progress.set_status(...)` or `transcript.add_segment(...)`. Its `state()` and `restore()` carry what it shows over when the window is rebuilt for another language or display scale.

To add an interface language, add a column to `i18n/messages.py` and a line to `UI_LANGS` in `i18n/__init__.py`. For a language written right to left, also add its code to `RTL_LANGS`: `tr()` then marks the text so Tk lays it out right to left, and wrapped labels break their lines themselves.

## License

[MIT](LICENSE)
