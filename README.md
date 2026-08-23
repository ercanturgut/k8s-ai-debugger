# 🚀 Kubernetes AI Debugger (k8s-ai-debugger)

An intelligent, real-time Kubernetes cluster monitoring tool that automatically detects pod crashes, captures log outputs, and leverages AI models to provide instant root-cause analysis and actionable resolution commands.

## 🛠️ Key Features
- **Real-Time K8s Event Watching:** Continuously monitors cluster events for `CrashLoopBackOff`, `ImagePullBackOff`, and `OOMKilled` states.
- **Automated Log Harvesting:** Extracts relevant failure logs instantly upon pod crash.
- **AI Diagnostics Engine:** Evaluates crash reasons and provides `kubectl` command solutions.

## 🏃 Quick Start

Clone the repository
git clone https://github.com/ercanturgut/k8s-ai-debugger.git
cd k8s-ai-debugger

Install dependencies
pip install -r requirements.txt

Run locally
python main.py