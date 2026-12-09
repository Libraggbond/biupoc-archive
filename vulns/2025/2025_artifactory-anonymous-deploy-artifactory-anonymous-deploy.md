---
title: 'artifactory-anonymous-deploy: Artifactory anonymous deploy'
cve: ''
severity: 高危
type: ''
vendor: jfrog
product: artifactory
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/artifactory-anonymous-deploy.yaml
biupoc_url: https://poc.biu.life/ti/J0mF8jv9k5vv3v5XjN5GidHJURe5cTjSoZaXXfyOp5CwDLjlT0fdczeCoxXgZLQYGiMxPvxoXcPTTk_0x6o
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/artifactory-anonymous-deploy.yaml
- https://github.com/ping-0day/templates/blob/main/artifactory_deploy.yaml
- https://www.tenable.com/plugins/was/114669
- https://jfrog.com/help/r/artifactory-the-methods-to-allow-anonymous-access/artifactory-the-methods-to-allow-anonymous-access
- https://www.errno.fr/artifactory/Attacking_Artifactory.html
- https://jfrog.com/help/r/artifactory-how-to-allow-anonymous-access-to-the-specific-artifacts-images-in-the-repository/how-to-allow-anonymous-access-to-the-specific-artifacts/images-in-the-repository
- https://orionx.foregenix.com/blog/jfrog-artifactory
- https://jfrog.com/help/r/artifactory-how-to-limit-anonymous-access-to-specific-repositories/artifactory-how-to-limit-anonymous-access-to-specific-repositories
- https://sourceforge.net/p/artifactory/mailman/artifactory-users/thread/AANLkTim+E5coPJUXPYCAsn1P-En7DQOZVKRMjCa+1wHz@mail.gmail.com/
- https://www.legitsecurity.com/blog/exposing-secrets-via-sdlc-tools-the-artifactory-case
---

# artifactory-anonymous-deploy: Artifactory anonymous deploy

> 数据来源：[BiuPoC](https://poc.biu.life/ti/J0mF8jv9k5vv3v5XjN5GidHJURe5cTjSoZaXXfyOp5CwDLjlT0fdczeCoxXgZLQYGiMxPvxoXcPTTk_0x6o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：artifactory
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Artifactory anonymous repo is exposed.

## PoC

```yaml
id: artifactory-anonymous-deploy

info:
  name: Artifactory anonymous deploy
  author: panch0r3d
  severity: high
  description: Artifactory anonymous repo is exposed.
  reference:
    - https://www.errno.fr/artifactory/Attacking_Artifactory.html
  metadata:
    max-request: 1
  tags: artifactory,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/artifactory/ui/repodata?deploy=true"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"repoKey"'
        part: body

      - type: status
        status:
          - 200

      - type: word
        words:
          - "application/json"
        part: header
# digest: 4a0a00473045022100c2f237d565ffbe9a8a55ac5ab1854d4b760b08a4b1ab8db1162db086f79aec3502207291b3430e662afb0a0cecbfbcad5871cd5d5a42082fae611d158cf6cedd911a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_artifactory-anonymous-deploy-artifactory-anonymous-deploy.yaml`](../../pocs/2025/2025_artifactory-anonymous-deploy-artifactory-anonymous-deploy.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/artifactory-anonymous-deploy.yaml
- https://github.com/ping-0day/templates/blob/main/artifactory_deploy.yaml
- https://www.tenable.com/plugins/was/114669
- https://jfrog.com/help/r/artifactory-the-methods-to-allow-anonymous-access/artifactory-the-methods-to-allow-anonymous-access
- https://www.errno.fr/artifactory/Attacking_Artifactory.html
- https://jfrog.com/help/r/artifactory-how-to-allow-anonymous-access-to-the-specific-artifacts-images-in-the-repository/how-to-allow-anonymous-access-to-the-specific-artifacts/images-in-the-repository
- https://orionx.foregenix.com/blog/jfrog-artifactory
- https://jfrog.com/help/r/artifactory-how-to-limit-anonymous-access-to-specific-repositories/artifactory-how-to-limit-anonymous-access-to-specific-repositories
- https://sourceforge.net/p/artifactory/mailman/artifactory-users/thread/AANLkTim+E5coPJUXPYCAsn1P-En7DQOZVKRMjCa+1wHz@mail.gmail.com/
- https://www.legitsecurity.com/blog/exposing-secrets-via-sdlc-tools-the-artifactory-case
