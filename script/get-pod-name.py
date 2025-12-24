import yaml

def get_pod_names_from_yaml(file_path):
    with open(file_path, 'r') as f:
        docs = yaml.safe_load_all(f)  # handle multi-doc YAML
        pod_names = []
        for doc in docs:
            if doc and doc.get("kind") == "Pod":
                metadata = doc.get("metadata", {})
                pod_name = metadata.get("name")
                if pod_name:
                    pod_names.append(pod_name)
        return pod_names


if __name__ == "__main__":
    file_path = "pods.yaml"  # replace with your YAML file path
    pod_names = get_pod_names_from_yaml(file_path)
    
    if pod_names:
        print("Pod Names found in YAML:")
        for name in pod_names:
            print("-", name)
    else:
        print("No Pods found in the YAML file.")
