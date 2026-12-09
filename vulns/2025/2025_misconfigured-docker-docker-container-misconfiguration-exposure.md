---
title: 'misconfigured-docker: Docker Container - Misconfiguration Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Docker
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/misconfigured-docker.yaml
biupoc_url: https://poc.biu.life/ti/o1f9QEiCytAxoCefvo54HOhPSldAOuN6tNcOclggfeBkDs9wsUA23Mhk9m9dFRQhF2JrseBY2Ip1HgPCIKHcaDMbZ2mkoAJ7SrRVwA
references:
- https://www.akto.io/test/docker-container-misconfiguration-exposure
- https://unit42.paloaltonetworks.com/misconfigured-and-exposed-container-services/
- https://www.crowdstrike.com/en-us/cybersecurity-101/cloud-security/image-container-exploitation/
- https://madhuakula.com/content/attacking-and-auditing-docker-containers-using-opensource/attacking-docker-containers/misconfiguration.html
- https://beaglesecurity.com/blog/vulnerability/misconfigured-docker-on-default-port.html
- https://www.securityscientist.net/blog/12-questions-and-answers-about-docker-socket-exposure-misconfiguration/
- https://infosecwriteups.com/attack-surface-exploiting-misconfigured-container-registries-fcc4e964a902
- https://thehackernews.com/2025/06/hackers-exploit-misconfigured-docker.html
- https://medium.com/@aiagentofchange/dockerfile-security-scanner-online-your-docker-containers-are-misconfigured-heres-how-to-catch-18f4b5692ea2
- https://iterasec.com/blog/container-security-vulnerabilities/
---

# misconfigured-docker: Docker Container - Misconfiguration Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o1f9QEiCytAxoCefvo54HOhPSldAOuN6tNcOclggfeBkDs9wsUA23Mhk9m9dFRQhF2JrseBY2Ip1HgPCIKHcaDMbZ2mkoAJ7SrRVwA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Docker
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

A Docker container misconfiguration was discovered. The Docker daemon can listen for Docker Engine API requests via three different types of Socket - unix, tcp, and fd. With tcp enabled, the default setup provides un-encrypted and un-authenticated direct access to the Docker daemon. It is conventional to use port 2375 for un-encrypted, and port 2376 for encrypted communication with the daemon.

## PoC

```yaml
id: misconfigured-docker

info:
  name: Docker Container - Misconfiguration Exposure
  author: dhiyaneshDK
  severity: critical
  description: A Docker container misconfiguration was discovered. The Docker daemon can listen for Docker Engine API requests via three different types of Socket - unix, tcp, and fd. With tcp enabled, the default setup provides un-encrypted and un-authenticated direct access to the Docker daemon. It is conventional to use port 2375 for un-encrypted, and port 2376 for encrypted communication with the daemon.
  reference:
    - https://madhuakula.com/content/attacking-and-auditing-docker-containers-using-opensource/attacking-docker-containers/misconfiguration.html
  metadata:
    max-request: 1
  tags: misconfig,docker,unauth,devops,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/images/json"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"ParentId":'
          - '"Containers":'
          - '"Labels":'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402207ac26b4454ceed7bca3a78039b93d1788a3c00b6a81133872aeca1b863587a0a0220408d75907d2d7aae3a8dc3767a911adabad1e78258bf750e6def8e3e4a10b36d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_misconfigured-docker-docker-container-misconfiguration-exposure.yaml`](../../pocs/2025/2025_misconfigured-docker-docker-container-misconfiguration-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/misconfigured-docker.yaml
- https://www.akto.io/test/docker-container-misconfiguration-exposure
- https://unit42.paloaltonetworks.com/misconfigured-and-exposed-container-services/
- https://www.crowdstrike.com/en-us/cybersecurity-101/cloud-security/image-container-exploitation/
- https://madhuakula.com/content/attacking-and-auditing-docker-containers-using-opensource/attacking-docker-containers/misconfiguration.html
- https://beaglesecurity.com/blog/vulnerability/misconfigured-docker-on-default-port.html
- https://www.securityscientist.net/blog/12-questions-and-answers-about-docker-socket-exposure-misconfiguration/
- https://infosecwriteups.com/attack-surface-exploiting-misconfigured-container-registries-fcc4e964a902
- https://thehackernews.com/2025/06/hackers-exploit-misconfigured-docker.html
- https://medium.com/@aiagentofchange/dockerfile-security-scanner-online-your-docker-containers-are-misconfigured-heres-how-to-catch-18f4b5692ea2
- https://iterasec.com/blog/container-security-vulnerabilities/
