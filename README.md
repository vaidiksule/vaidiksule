<a href="https://vaidik.tech"><img src="assets/hero.svg" width="100%" alt="vaidik sule. i build products people can actually use. based in indore, india."></a>

<p align="center">
<a href="https://vaidik.tech"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-site-dark.svg"><img src="assets/btn-site-light.svg" height="38" alt="vaidik.tech"></picture></a>&nbsp;
<a href="https://x.com/VaidikSule"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-x-dark.svg"><img src="assets/btn-x-light.svg" height="38" alt="x"></picture></a>&nbsp;
<a href="https://www.linkedin.com/in/vaidiksule"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-linkedin-dark.svg"><img src="assets/btn-linkedin-light.svg" height="38" alt="linkedin"></picture></a>&nbsp;
<a href="mailto:vaidiksule@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-email-dark.svg"><img src="assets/btn-email-light.svg" height="38" alt="email"></picture></a>&nbsp;
</p>

<br>

### things i've built

<p align="center">
<a href="https://lazur.app"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-lazur-dark.svg"><img src="assets/card-lazur-light.svg" width="49%" alt="lazur, an ai friend by your cursor"></picture></a>
<a href="https://getsentimate.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-getsentimate-dark.svg"><img src="assets/card-getsentimate-light.svg" width="49%" alt="getsentimate, youtube comments into insight"></picture></a>
<a href="https://www.roastthepage.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-roastthepage-dark.svg"><img src="assets/card-roastthepage-light.svg" width="49%" alt="roastthepage, finds what kills conversions"></picture></a>
<a href="https://amisearchable.cc"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-amisearchable-dark.svg"><img src="assets/card-amisearchable-light.svg" width="49%" alt="amisearchable, ai search readiness badge"></picture></a>
<a href="https://github.com/vaidiksule/finfluence"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-finfluence-dark.svg"><img src="assets/card-finfluence-light.svg" width="49%" alt="finfluence, 3d graph of market news"></picture></a>
<a href="https://github.com/vaidiksule/blackeye"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-blackeye-dark.svg"><img src="assets/card-blackeye-light.svg" width="49%" alt="blackeye, a blockchain in python"></picture></a>
<a href="https://github.com/vaidiksule/MemoryLens"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-memorylens-dark.svg"><img src="assets/card-memorylens-light.svg" width="49%" alt="memorylens, remembers faces and conversations"></picture></a>
<a href="https://github.com/vaidiksule/focal_ai"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-focal-dark.svg"><img src="assets/card-focal-light.svg" width="49%" alt="focal ai, five agents debate your idea"></picture></a>
</p>

<p align="center"><a href="https://vaidik.tech/projects.html"><b>see all 26 projects →</b></a></p>

<br>

<a href="https://github.com/vaidiksule?tab=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/activity-dark.svg"><img src="assets/activity-light.svg" width="100%" alt="a year of github activity as a small 3d city"></picture></a>

<br>

### under the hood

<details>
<summary><b>blackeye</b>: how a block gets made in my blockchain</summary>
<br>

```mermaid
flowchart LR
    W([wallet]) -- signs with ecdsa --> T[transaction]
    T --> V{signature valid?}
    V -- no --> X[rejected]
    V -- yes --> M[(mempool)]
    M --> R[merkle root]
    R --> H[block header]
    H --> P{"sha256(sha256(header + nonce)) below target?"}
    P -- "no, nonce + 1" --> P
    P -- yes --> B[new block]
    B --> C[(chain)]
    C -- hash of last block --> H
```

Mining means finding a nonce $n$ that makes the hash small enough:

$$\text{SHA256}(\text{SHA256}(\text{header} \parallel n)) \le \text{target}$$

[read the code →](https://github.com/vaidiksule/blackeye)

</details>

<details>
<summary><b>memorylens</b>: listen, see, remember</summary>
<br>

```mermaid
sequenceDiagram
    participant Y as you
    participant B as browser
    participant A as fastapi
    participant F as insightface
    participant G as gemini
    participant D as mongodb
    Y->>B: meet someone
    B->>A: live video and audio
    A->>F: who is this?
    F->>D: match the face
    D-->>B: name and last conversation
    A->>G: transcript of what was said
    G->>D: summary, topics, mood
    Note over Y,D: next time you meet, it already knows
```

[read the code →](https://github.com/vaidiksule/MemoryLens)

</details>

<details>
<summary><b>timeline</b>: from a booking app to an ai company</summary>
<br>

```mermaid
timeline
    2023 : flight booking app in python and mysql
    2024 : 36 hour hackathon with omáda : 21 small python projects : aivello, research for podcast hosts : a blockchain from scratch
    2025 : well.io : visionparse : focal ai
    2026 : memorylens : launchangel : finfluence : amisearchable : lazur
```

</details>

<br>

### built with

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg"><img src="assets/stack-light.svg" width="100%" alt="typescript, python, next.js, react, fastapi, django, gemini, openai and more"></picture>

<br>

<p align="center"><sub>every picture here is drawn in code, and the activity city rebuilds itself every day. <a href="scripts">see how</a></sub></p>
