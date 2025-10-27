#  Effective AI Virtual Reality Exposure Therapy for Claustrophobia

## Overview
This Unity-based **VRET Manager** controls the full flow of an **exposure therapy session** for claustrophobia.
It dynamically manages **360° video environments**, monitors **user head movement and interaction patterns**, and triggers **calm scenarios** when signs of stress are detected.
At the end of the session, it calls **PDF report generator** that summarizes the patient’s performance and therapy data.

---

## Features

- **Level Navigation Controls:** The user can progress through therapy using dedicated buttons — “Next Level” (red, signifies caution/difficulty) to move forward and “Cycle Scene” (blue, neutral for exploration) to switch between scenarios within a level.
- **Calm Scenario Button:** A manual “Calm Scene” (green, safety/relief) button allows the therapist or user to instantly switch to a relaxing 360° environment during moments of discomfort.
> These color cues are intentionally chosen to help patients instinctively recognize their action during therapy.
- **Head Movement Tracking:** Continuously tracks user head rotation and movement to detect signs of panic and trigger calm scenarios automatically.
- **Session Reporting:** Interfaces with a `ReportGenerator` to log times, panic button presses, and generate detailed therapy reports in PDF format.
- **360° Skybox Integration:** Uses a custom & fixated `RenderTexture` to project every video clips directly onto the skybox for full VR immersion.

---

## Repository Structure
```
├── Demo/ # Sample demonstration video of therapy session
├── Output_PDFs/ # Generated PDF reports of session data
├── VRETManager.cs # Core logic controlling therapy flow
└── README.md
```
---
## Scene Creation
- **Skybox AI** is used to generate equirectangular 360° environment images based on custom prompts.
- The images are imported into **OpenShot** to create short looping video clips.
- The clips are encoded in **H.265 format** using **HandBrake** for optimized performance.
- Finally, **spatial 360° metadata** is injected to make the videos compatible with Unity’s skybox rendering system.

---
##  How to Run

### 1. Android Deployment
- Install the provided **`VRET.apk`** on your Android device or VR headset (supports Android 12–13, ARM64).
- Launch the app to begin the therapy session.
- The experience runs automatically, adapting difficulty levels and generating a session report on completion.

### 2. Windows Deployment
- Run the **`VRET.exe`** file on any Windows system (recommended: 1920×1080 resolution).
- Compatible with mouse, keyboard, or game controller input.
- On session completion, a PDF report is automatically generated and stored in the `Output_PDFs/` folder.

---
## Author’s Contribution

This repository includes the core **Unity (C#)** implementation and **Skybox AI integration** that I primarily developed and maintained.
My key contributions include:
- Structuring the **therapy progression system** (level transitions, calm scenes, difficulty cycles).
- Designed **UI** in Unity and deployment of application in both **Android** and **Windows**.
- Designed structured prompts for **Skybox AI** to generate equirectangular 360° therapy scene.
- Converting equirectangular images into deployable 360° VR scenes using the described workflow.
- Managing the **overall session logic**, including timing, input handling, and state transitions.

Other supporting modules (heart rate monitor, UDP receiver, and PDF report generator) were collaboratively built and are referenced for context but not included here.

---
## Additional Modules (Not Included in This Repository)

The full VRET system integrates multiple components developed collaboratively:

- **Heart Rate Monitor (Python & C#):**
  Captures real-time heart rate data from a smartwatch using a UDP receiver, then transmits it to Unity for adaptive scene control.

- **UDP Communication Module:**
  Enables live data exchange between external sensors (e.g., smartwatch) and the Unity-based VR environment.

- **PDF Report Generator (Python):**
  Generates post-session reports summarizing heart rate trends, session durations, and level progression.

> *Note:* These modules are part of the broader project but not included in this repository to maintain modularity and prevent redundancy.
