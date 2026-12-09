---
title: 'kubernetes-exposing-docker-socket-hostpath: Kubernetes Exposing Host''s Docker Socket'
cve: ''
severity: 高危
type: ''
vendor: ''
product: kubernetes
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/kubernetes-exposing-docker-socket-hostpath.yaml
biupoc_url: https://poc.biu.life/ti/OyIT6bOAQDhuy1CvGwKQOq3UmPVupXzqvWYWBUCJ_2un81u64aMeOpVKw-w15eDxUDtkM6OnrmX5tCE4ibPkor4-7Ram9WpHyiP4-tgLpWof-nJmWsw
references:
- https://cve.imfht.com/poc_detail/688f792406de65d12c775060d9ed54cd57da044d?lang=en
- https://cve.imfht.com/poc_detail/688f792406de65d12c775060d9ed54cd57da044d
- https://stackoverflow.com/questions/58622015/using-docker-socket-in-kubernetes-pod
- https://battox.medium.com/docker-in-docker-at-airflow-956ccd94dbc6
- https://devops.stackexchange.com/questions/2506/docker-in-kubernetes-deployment
- https://hub.datree.io/built-in-rules/prevent-mounting-docker-socket
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/kubernetes/docker_daemon_socket_is_exposed_to_containers/
- https://kubesec.io/basics/spec-volumes-hostpath-path-var-run-docker-sock/
- https://blog.quarkslab.com/why-is-exposing-the-docker-socket-a-really-bad-idea.html
- https://kubernetes.io/docs/concepts/storage/volumes/
---

# kubernetes-exposing-docker-socket-hostpath: Kubernetes Exposing Host's Docker Socket

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OyIT6bOAQDhuy1CvGwKQOq3UmPVupXzqvWYWBUCJ_2un81u64aMeOpVKw-w15eDxUDtkM6OnrmX5tCE4ibPkor4-7Ram9WpHyiP4-tgLpWof-nJmWsw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：kubernetes
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Exposing host's Docker socket to containers via a volume.

## PoC

```yaml
id: kubernetes-exposing-docker-socket-hostpath

info:
  name: Kubernetes Exposing Host's Docker Socket
  author: dwisiswant0
  severity: high
  description: Exposing host's Docker socket to containers via a volume.
  impact: |
    The owner of this socket is root. Giving someone access to it is equivalent
    to giving unrestricted root access to your host.
  remediation: Remove 'docker.sock' from hostpath to prevent this.
  reference:
    - https://kubernetes.io/docs/concepts/storage/volumes/#hostpath
    - https://kubernetes.io/docs/concepts/policy/pod-security-policy/#volumes-and-file-systems
    - https://kubernetes.io/docs/tasks/configure-pod-container/security-context/
    - https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html#rule-1-do-not-expose-the-docker-daemon-socket-even-to-the-containers
  tags: cloud,devops,kubernetes,k8s

flow: |
  code(1);
  for (let pod of template.items) {
    pod = JSON.parse(pod);
    if (!pod.spec.hasOwnProperty('volumes')) continue;
    for (const volume of pod.spec.volumes) {
      if (volume.hasOwnProperty('hostPath')) {
        if (!volume.hostPath.hasOwnProperty('path')) continue;
        const path = volume.hostPath.path;
        if (path && path !== '/var/run/docker.sock') continue
      }
      set('volume', JSON.stringify(volume));
      set('pod', pod.metadata.name);
      set('namespace', pod.metadata.namespace);
      code(2)
    }
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: kubectl get pods --all-namespaces --output=json
    extractors:
      - type: json
        name: items
        internal: true
        json:
          - '.items[]'

  - engine:
      - sh
      - bash
    source: echo -e '$volume'

    matchers:
      - type: word
        words:
          - "/var/run/docker.sock"

    extractors:
      - type: dsl
        dsl:
          - '"Exposed Docker socket via a volume in the " + pod + " pod of " + namespace + " namespace"'
# digest: 490a004630440220118723a85165514f59da64d85df3822f05a47ab5fc3e1e2a01ea0d06cb8d58110220147f70004616c4ee4b84fc2137e253c00a1908207be5e1cfb70b86cb586e0ba3:9e2dfd48464943e7ca3816f5f86e5507
```

独立文件：[`pocs/2025/2025_kubernetes-exposing-docker-socket-hostpath-kubernetes-exposing-host-s-docker-socket.yaml`](../../pocs/2025/2025_kubernetes-exposing-docker-socket-hostpath-kubernetes-exposing-host-s-docker-socket.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/kubernetes-exposing-docker-socket-hostpath.yaml
- https://cve.imfht.com/poc_detail/688f792406de65d12c775060d9ed54cd57da044d?lang=en
- https://cve.imfht.com/poc_detail/688f792406de65d12c775060d9ed54cd57da044d
- https://stackoverflow.com/questions/58622015/using-docker-socket-in-kubernetes-pod
- https://battox.medium.com/docker-in-docker-at-airflow-956ccd94dbc6
- https://devops.stackexchange.com/questions/2506/docker-in-kubernetes-deployment
- https://hub.datree.io/built-in-rules/prevent-mounting-docker-socket
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/kubernetes/docker_daemon_socket_is_exposed_to_containers/
- https://kubesec.io/basics/spec-volumes-hostpath-path-var-run-docker-sock/
- https://blog.quarkslab.com/why-is-exposing-the-docker-socket-a-really-bad-idea.html
- https://kubernetes.io/docs/concepts/storage/volumes/
