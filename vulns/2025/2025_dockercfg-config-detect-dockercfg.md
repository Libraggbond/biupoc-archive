---
title: 'dockercfg-config: Detect .dockercfg'
cve: ''
severity: 高危
type: ''
vendor: ''
product: docker.cfg
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/dockercfg-config.yaml
biupoc_url: https://poc.biu.life/ti/RmngC0-V2_BSZMW-glCTV56ZsfVjr-uM_fS8wCmqWA_UrxsfxSkTEI3OIGk1W5_Orv34vNo
references:
- https://stackoverflow.com/questions/35519072/docker-config-json-vs-dockercfg
- https://github.com/containers/image/issues/1290
- https://kubernetes.io/docs/reference/kubectl/generated/kubectl_create/kubectl_create_secret_docker-registry/
- https://github.com/GoogleContainerTools/jib/issues/2260
- https://access.redhat.com/solutions/1329473
- https://github.com/containers/skopeo/issues/1514
- https://www.scribd.com/document/750003702/nykaa
- https://forums.docker.com/t/cannot-find-a-docker-config-file-on-my-mac/37718
- https://www.flatcar.org/docs/latest/container-runtimes/registry-authentication/
- https://forum.gitlab.com/t/debug-credentials-from-root-docker-config-json-vs-credentials-from-payload-with-gitlab-runner-and-container-registry/87757
---

# dockercfg-config: Detect .dockercfg

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RmngC0-V2_BSZMW-glCTV56ZsfVjr-uM_fS8wCmqWA_UrxsfxSkTEI3OIGk1W5_Orv34vNo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：docker.cfg
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Docker registry authentication data

## PoC

```yaml
id: dockercfg-config

info:
  name: Detect .dockercfg
  author: geeknik
  severity: high
  description: Docker registry authentication data
  metadata:
    max-request: 2
  tags: docker,exposure,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.dockercfg"
      - "{{BaseURL}}/.docker/config.json"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"email":'
          - '"auth":'
        condition: and

      - type: word
        part: header
        words:
          - "text/plain"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502202d88d2fba39b1502b5ce7dfd3eff7ecc0f4d4276932fed23e188b9db063e936f022100a89f3f600c321f39f6dc381f4ba92baafbdc60faa9e00024595de3766b51c28b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dockercfg-config-detect-dockercfg.yaml`](../../pocs/2025/2025_dockercfg-config-detect-dockercfg.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/dockercfg-config.yaml
- https://stackoverflow.com/questions/35519072/docker-config-json-vs-dockercfg
- https://github.com/containers/image/issues/1290
- https://kubernetes.io/docs/reference/kubectl/generated/kubectl_create/kubectl_create_secret_docker-registry/
- https://github.com/GoogleContainerTools/jib/issues/2260
- https://access.redhat.com/solutions/1329473
- https://github.com/containers/skopeo/issues/1514
- https://www.scribd.com/document/750003702/nykaa
- https://forums.docker.com/t/cannot-find-a-docker-config-file-on-my-mac/37718
- https://www.flatcar.org/docs/latest/container-runtimes/registry-authentication/
- https://forum.gitlab.com/t/debug-credentials-from-root-docker-config-json-vs-credentials-from-payload-with-gitlab-runner-and-container-registry/87757
