<div align="center">

<img src="assets/winter-header.svg" width="100%" alt="Priyanshu Joshi — founder of KNOC8 · AI agents · systems · hardware" />

<a href="https://github.com/priyanshujoshi12363"><img src="https://readme-typing-svg.demolab.com?font=Bricolage+Grotesque&weight=600&size=22&duration=2600&pause=1000&color=A5E3FF&center=true&vCenter=true&width=640&height=40&lines=AI+agents+that+act+on+real+computers;An+AI-native+OS+written+from+scratch;Hardware+that+listens;From+intelligence+to+silicon" alt="AI agents that act on real computers · an AI-native OS written from scratch · hardware that listens · from intelligence to silicon" /></a>

<a href="https://github.com/priyanshujoshi12363?tab=repositories"><img src="https://img.shields.io/badge/GitHub-repositories-0c1a2e?style=flat-square&logo=github&logoColor=a5e3ff" alt="GitHub" /></a>
<a href="https://instagram.com/randomxhads"><img src="https://img.shields.io/badge/Instagram-@randomxhads-0c1a2e?style=flat-square&logo=instagram&logoColor=a5e3ff" alt="Instagram" /></a>

</div>

<img src="assets/h-about.svg" width="100%" alt="About me" />

I'm Priyanshu, a second-year B.Tech student in Artificial Intelligence & Machine Learning at Parul University, Vadodara, and the founder of **KNOC8**.

Most AI lives inside a chat box. I'm interested in what happens when it gets out: when an agent can actually operate your computer, when a small device on your desk can listen and act, and when the operating system and even the chip are designed with intelligence in mind. That's why my work runs across the whole stack: Next.js and Node at the top, Python and PyTorch for the models, ESP32s, sensors and Raspberry Pis for the hardware, and C, ARM64 and RISC-V assembly when I want to understand what the machine is really doing.

I learn by building, usually under pressure. I was a **finalist at the India AI Impact Buildathon** and have built projects for Smart India Hackathon and Kanad S.H.I.E.L.D. 2026 with the Ahmedabad Cyber Crime Branch. My goal isn't only to be a good engineer. I want to turn these projects into products and a company that solves real problems, and to add to India's tech ecosystem while doing it.

> *Learn continuously, experiment fearlessly, execute relentlessly.*

<img src="assets/winter-divider.svg" width="100%" alt="" />

<img src="assets/h-knoc8.svg" width="100%" alt="KNOC8" />

<img src="assets/media/knoc8-hero-front.jpg" width="100%" alt="Knoc8 hardware AI agent" />

**KNOC8** is the startup I founded to build across the whole stack of intelligent computing: the AI models, the software that connects them to machines, and eventually the hardware they run on.

| Layer | What we're building | Status |
|:--|:--|:--|
| **Intelligence** | **Knoc8 Hardware AI Agent**: AI that acts in the real world · **Nigixmosha**: AI audio creation · **Layer-Memory**: research into how small language models remember | Beta · in development · experimental |
| **Systems** | **[KnocOS](https://github.com/priyanshujoshi12363/Knoc_OS)**: an AI-native operating system written from scratch · **KnocLM Studio**: a workspace for working with language models | Early development · coming soon |
| **Silicon** | **KNOC8 Silicon**: long-term research into chip design and AI-focused hardware · **Edge AI**: models that run locally | Research |

### Knoc8 Hardware AI Agent &nbsp;`beta`

**A tiny desk companion that runs your Windows PC by voice. Private, fully local, and a little bit alive.**

Hold the button on the cube and ask. Knoc8 hears you, works out what to do, and does it on your computer: it opens YouTube, searches Google, asks an AI, opens your chats and files. A small pill at the top of the screen shows each step as it happens, so you never have to guess what it's doing.

<img src="assets/media/knoc8-in-action.gif" width="100%" alt="Knoc8 reacting to a press, then driving apps on the PC" />

<table>
  <tr>
    <td width="50%"><img src="assets/media/knoc8-hand-press.jpg" width="100%" alt="Pressing Knoc8 to talk" /></td>
    <td width="50%"><img src="assets/media/knoc8-night-desk.jpg" width="100%" alt="Knoc8 on a desk at night" /></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/media/knoc8-macro-eyes.jpg" width="100%" alt="Knoc8 face close-up" /></td>
    <td width="50%"><img src="assets/media/knoc8-hero-angle.jpg" width="100%" alt="Knoc8 three-quarter view" /></td>
  </tr>
</table>

- **Safe by design:** it never types a password, text on a web page is never treated as a command, and updates are signed and only installed when you choose.
- **Present only when plugged in:** Knoc8 wakes up when the cube is plugged in over USB-C and sleeps when it's unplugged. Nothing runs in the background without it.
- **Hardware + AI + desktop:** a 3D-printed body, a screen face that reacts ("hold to talk", "listening…", "thinking…"), and a Windows agent that controls the apps.

<sub>Windows 10 / 11 · pre-booking open · made in India, with a lot of PLA · <a href="https://github.com/priyanshujoshi12363/knoc8-user">knoc8-user</a></sub>

<img src="assets/winter-divider.svg" width="100%" alt="" />

<a href="https://github.com/priyanshujoshi12363/Knoc_OS"><img src="assets/h-knocos.svg" width="100%" alt="KnocOS" /></a>

**An AI-native operating system where intelligence is part of the kernel's world, not an app running on top of it.**

KnocOS is a bare-metal **RISC-V 64-bit** operating system I'm writing from scratch in C and RISC-V assembly, with no standard library and no firmware. It boots in machine mode, drops to supervisor mode, and brings up its own drivers, memory, scheduler, file system, networking and a full desktop, all running on QEMU's `virt` machine. It's at **v0.38** and in early development, with CI on every change.

<a href="https://github.com/priyanshujoshi12363/Knoc_OS"><img src="assets/media/knocos-desktop.jpg" width="100%" alt="The KnocOS desktop: Files and a Terminal running knocsh" /></a>

<table>
  <tr>
    <td width="50%"><img src="assets/media/knocos-boot.jpg" width="100%" alt="KnocOS boot screen" /><br /><sub><b>Boot screen</b></sub></td>
    <td width="50%"><img src="assets/media/knocos-knocbar.jpg" width="100%" alt="Knoc Bar: search by meaning" /><br /><sub><b>Knoc Bar:</b> open apps, find files by name and by meaning, ask, run</sub></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/media/knocos-assist.jpg" width="100%" alt="Assist asking before a change" /><br /><sub><b>Assist:</b> the AI shows every change first, and you allow or deny it</sub></td>
    <td width="50%"><img src="assets/media/knocos-paper.jpg" width="100%" alt="The Paper theme" /><br /><sub><b>Paper theme:</b> Graphite or Paper, five accents, drawn wallpapers</sub></td>
  </tr>
</table>

- **AI in the OS, running locally:** with a Qwen model on disk, Knoc runs it on dedicated AI cores. No cloud.
- **Knoc Bar:** one box for everything. Type `groceries` or `the invoice from last month` and it finds files **by meaning**, with a live preview.
- **Assist with change sets:** Knoc can read and search on its own, but anything that changes your files becomes a card you **Allow** or **Deny**. Every allowed change can be **undone**, and crash reports are one tab away.
- **A real desktop:** draggable, snappable windows, a terminal with `knocsh`, `bash`, Lua and BusyBox, a file manager, an editor, an image viewer, a system monitor, an HTTPS text browser and even a C compiler (`tcc`).
- **Built from the metal up:** UART, PLIC and timer interrupts, virtio block, GPU, input and network drivers, paging, processes, syscalls and its own file system.

<sub>The screenshots are real: a script boots KnocOS in QEMU, types and clicks through it and saves them. · <a href="https://github.com/priyanshujoshi12363/Knoc_OS">Knoc_OS</a></sub>

<img src="assets/winter-divider.svg" width="100%" alt="" />

<img src="assets/sleigh.svg" width="100%" alt="Santa's sleigh delivering four projects" />

<table>
  <tr>
    <td width="50%"><a href="https://github.com/priyanshujoshi12363/code-seek"><img src="assets/gift-codeseek.svg" width="100%" alt="CodeSeek — a 125M-parameter LLM trained from scratch" /></a></td>
    <td width="50%"><a href="https://github.com/priyanshujoshi12363/riscv-lab"><img src="assets/gift-risc-v.svg" width="100%" alt="RISC-V lab — computer architecture from the instruction up" /></a></td>
  </tr>
  <tr>
    <td width="50%"><a href="https://github.com/priyanshujoshi12363/Crime-Gpt"><img src="assets/gift-crimegpt.svg" width="100%" alt="CrimeGPT — offline AI for police" /></a></td>
    <td width="50%"><a href="https://github.com/priyanshujoshi12363/Morse-Chat"><img src="assets/gift-morse-chat.svg" width="100%" alt="Morse-Chat — phones talking with light" /></a></td>
  </tr>
</table>

<img src="assets/winter-divider.svg" width="100%" alt="" />

<img src="assets/h-tech.svg" width="100%" alt="Tech I work with" />

<p>
<img src="https://skillicons.dev/icons?i=py,ts,js,cpp,c,kotlin,pytorch,opencv,nodejs,fastapi,nextjs,react,mongodb,postgres,firebase,arduino,raspberrypi,linux,docker,git&perline=10" alt="Python, TypeScript, JavaScript, C++, C, Kotlin, PyTorch, OpenCV, Node.js, FastAPI, Next.js, React, MongoDB, Postgres, Firebase, Arduino, Raspberry Pi, Linux, Docker, Git" />
</p>

Also: ESP32 / ESP-IDF, ARM64 and RISC-V assembly, QEMU, GDB, SystemVerilog, MediaPipe, WebSockets, React Native, Electron.

<br />

<img src="assets/winter-footer.svg" width="100%" alt="Learn continuously. Experiment fearlessly. Execute relentlessly. Building KNOC8 from Vadodara, India." />
