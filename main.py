import time
from kubernetes import client, config, watch

def analyze_error_with_ai(logs):
    # İlerleyen adımlarda buraya OpenAI veya Ollama API çağrısı bağlayacağız
    print("[AI ANALİZİ]: Pod çöktü! Olası Neden: Out Of Memory (OOMKilled) veya Hatalı Görsel.")
    print(f"[LOG ÖZETİ]: {logs[-200:]}")

def main():
    try:
        config.load_kube_config() # Yerel kubeconfig kullanır
    except:
        config.load_incluster_config() # Kubernetes içinde çalışırsa

    v1 = client.CoreV1Api()
    w = watch.Watch()

    print("Kubernetes AI Debugger dinlemede...")
    for event in w.stream(v1.list_pod_for_all_namespaces):
        pod = event['object']
        status = pod.status.phase
        if status in ["Failed", "CrashLoopBackOff"]:
            print(f"Hata tespit edildi: {pod.metadata.name} - Durum: {status}")
            # Pod loglarını çek
            try:
                logs = v1.read_namespaced_pod_log(name=pod.metadata.name, namespace=pod.metadata.namespace)
                analyze_error_with_ai(logs)
            except Exception as e:
                print(f"Log çekilemedi: {e}")

if __name__ == "__main__":
    main()