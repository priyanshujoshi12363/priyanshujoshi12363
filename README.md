<div align="center">

<img src="assets/winter-header.svg" width="100%" alt="Priyanshu Joshi — founder of KNOC8 · AI agents · systems · hardware" />

<a href="https://github.com/priyanshujoshi12363"><img src="https://readme-typing-svg.demolab.com?font=Bricolage+Grotesque&weight=600&size=22&duration=2600&pause=1000&color=A5E3FF&center=true&vCenter=true&width=640&height=40&lines=AI+agents+that+act+on+real+computers;Hardware+that+listens;From+intelligence+to+silicon" alt="AI agents that act on real computers · hardware that listens · from intelligence to silicon" /></a>

<a href="https://github.com/priyanshujoshi12363?tab=repositories"><img src="https://img.shields.io/badge/GitHub-repositories-0c1a2e?style=flat-square&logo=github&logoColor=a5e3ff" alt="GitHub" /></a>
<a href="https://instagram.com/randomxhads"><img src="https://img.shields.io/badge/Instagram-@randomxhads-0c1a2e?style=flat-square&logo=instagram&logoColor=a5e3ff" alt="Instagram" /></a>

</div>

## ❄ About me

I'm Priyanshu, a second-year B.Tech student in Artificial Intelligence & Machine Learning at Parul University, Vadodara, and the founder of **KNOC8**.

Most AI lives inside a chat box. I'm interested in what happens when it gets out: when an agent can actually operate your computer, when a small device on your desk can listen and act, and when the operating system and even the chip are designed with intelligence in mind. That's why my work runs across the whole stack: Next.js and Node at the top, Python and PyTorch for the models, ESP32s, sensors and Raspberry Pis for the hardware, and ARM64 and RISC-V assembly when I want to understand what the machine is really doing.

I learn by building, usually under pressure. I was a **finalist at the India AI Impact Buildathon** and have built projects for Smart India Hackathon and Kanad S.H.I.E.L.D. 2026 with the Ahmedabad Cyber Crime Branch. My goal isn't only to be a good engineer. I want to turn these projects into products and a company that solves real problems, and to add to India's tech ecosystem while doing it.

> *Learn continuously, experiment fearlessly, execute relentlessly.*

<img src="assets/winter-divider.svg" width="100%" alt="" />

## ❄ KNOC8: from intelligence to silicon

<img src="assets/media/knoc8-hero-front.jpg" width="100%" alt="Knoc8 hardware AI agent" />

**KNOC8** is the startup I founded to build across the whole stack of intelligent computing: the AI models, the software that connects them to machines, and eventually the hardware they run on.

| Layer | What we're building | Status |
|:--|:--|:--|
| **Intelligence** | **Knoc8 Hardware AI Agent**: AI that acts in the real world · **Nigixmosha**: AI audio creation · **Layer-Memory**: research into how small language models remember | Beta · in development · experimental |
| **Systems** | **KnocOS**: an experimental OS where AI agents, memory and intelligent services sit closer to the kernel · **KnocLM Studio**: a workspace for working with language models | R&D · coming soon |
| **Silicon** | **KNOC8 Silicon**: long-term research into chip design and AI-focused hardware · **Edge AI**: models that run locally | Research |

<sub>Honest status on each: later layers describe direction, not shipped technology.</sub>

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

## ❄ More of my work

**🧊 KnocOS** &nbsp;`R&D · KNOC8`<br />
An experimental operating system built around one question: what changes when AI agents, memory and intelligent services live close to the kernel instead of inside an app on top of it? KnocOS is the systems layer of KNOC8.

**🧊 [CodeSeek](https://github.com/priyanshujoshi12363/code-seek)** &nbsp;`125M-parameter LLM, trained from scratch`<br />
A GPT-style decoder-only transformer built and trained from random weights in PyTorch, with no pre-trained shortcuts. It has 12 layers, 768 hidden dimensions, RoPE and SwiGLU, and a 16K-token vocabulary. It was trained on 200 MB+ of stories and conversations for about 45 hours on a single 6 GB GTX 1660 Ti, and specialises in storytelling and low-level code (C, assembly, kernels).

**🧊 [RISC-V lab](https://github.com/priyanshujoshi12363/riscv-lab)** &nbsp;`computer architecture`<br />
Learning how a processor really works, one instruction at a time. Each experiment traces RISC-V assembly through machine code, registers and memory to execution on an RV64 QEMU machine, using objdump, readelf and GDB. It runs from registers and branches to the ABI, CSRs, traps, the MMU and page tables. The road ahead: a RISC-V OS kernel, then a custom CPU in SystemVerilog.

**🧊 [CrimeGPT](https://github.com/priyanshujoshi12363/Crime-Gpt)** &nbsp;`offline AI · public safety`<br />
AI crime documentation and legal intelligence for police that runs completely offline: no internet, no cloud, no data leaving the station. Officers file an incident and the AI suggests the applicable sections of law. Built for Kanad S.H.I.E.L.D. 2026 with the Ahmedabad Cyber Crime Branch.

**🧊 [Morse-Chat](https://github.com/priyanshujoshi12363/Morse-Chat)** &nbsp;`optical communication`<br />
Two phones talk using light. One phone blinks your message in Morse code with its torch, and the other watches through its camera, decodes the flashes and shows the text in real time. No internet, no Bluetooth, no SIM: just the flashlight and camera every phone already has.

<img src="assets/winter-divider.svg" width="100%" alt="" />

## ❄ Tech I work with

<p>
<img src="https://skillicons.dev/icons?i=py,ts,js,cpp,c,kotlin,pytorch,opencv,nodejs,fastapi,nextjs,react,mongodb,postgres,firebase,arduino,raspberrypi,linux,docker,git&perline=10" alt="Python, TypeScript, JavaScript, C++, C, Kotlin, PyTorch, OpenCV, Node.js, FastAPI, Next.js, React, MongoDB, Postgres, Firebase, Arduino, Raspberry Pi, Linux, Docker, Git" />
</p>

Also: ESP32 / ESP-IDF, ARM64 and RISC-V assembly, QEMU, GDB, SystemVerilog, MediaPipe, WebSockets, React Native, Electron.

<br />

<img src="assets/winter-footer.svg" width="100%" alt="Learn continuously. Experiment fearlessly. Execute relentlessly. Building KNOC8 from Vadodara, India." />
