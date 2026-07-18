# Edge AI: Real-Time Camera Pulse Oximeter

A real-time edge-computing application that extracts physiological cardiovascular waveforms using standard webcam hardware. By analyzing microscopic blood volume changes under the skin via Remote Photoplethysmography (rPPG), the platform calculates real-time pulse dynamics and relative oxygen saturation without contact.

## 🧬 Clinical Purpose & Industry Impact
Traditional digital signal processing happens offline on static datasets. This project moves complex signal tracking onto live edge systems. By identifying a user's face, anchoring regions of interest over thin epidermal tissue layers (forehead), and extracting subtle color changes across RGB spectral bands, the core processor estimates live cardiovascular metrics. 

This functional software prototype models advanced software-driven telemetry systems built by regional innovation developers like *Oceanit Laboratories*.

## ⚙️ Technical Architecture
* **`src/oximeter_engine.py`**: Houses the core processing math. Uses a 2nd-order Butterworth bandpass filter (restricted to 0.75Hz–2.5Hz to isolate human heart rates between 45–150 BPM) and tracks discrete Power Spectral Densities utilizing Fast Fourier Transforms (FFT).
* **`app.py`**: Manages real-time capture threads. Employs MediaPipe Face Detection matrices to run localized bounding box coordinate systems and overlays information using OpenCV frame pipelines.
* **`dashboard.py`**: A clean, modular Tkinter dashboard interface providing simple standalone controls for operators.

## 🚀 Execution Guide
Activate your local environment sandbox and launch your dedicated system module directly:
```bash
source venv/bin/activate
python3 dashboard.py
```
