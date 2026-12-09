---
title: 'jfrog-artifactory-exposure: JFrog Artifactory Artifacts Exposure'
cve: ''
severity: 低危
type: ''
vendor: jfrog
product: JFrog Artifactory
published: '2025-12-12'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jfrog-artifactory-exposure.yaml
biupoc_url: https://poc.biu.life/ti/HI_kc0zy5-VvTRRQPvpdyENDKdI-8TTnZpiTXH-IqHapMPnOuTvruSnh4ZpL4hxCTI_JvqPPC6GVaNtCMgROmz8y
references:
- https://pentest-tools.com/vulnerabilities-exploits/jfrog-artifactory-artifacts-exposure_28304
- https://s4e.io/tools/jfrog-artifactory-artifacts-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/jfrog-artifactory-build-exposure.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/jfrog-artifactory-exposure.yaml
- https://orionx.foregenix.com/blog/jfrog-artifactory
- https://www.legitsecurity.com/blog/exposing-secrets-via-sdlc-tools-the-artifactory-case
- https://docs.jfrog.com/releases/docs/jfrog-security-advisories
- https://pentest-tools.com/vulnerabilities-exploits/jfrog-artifactory-build-exposure_28458
- https://s4e.io/tools/jfrog-artifactory-build-exposure-detection-scanner
---

# jfrog-artifactory-exposure: JFrog Artifactory Artifacts Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HI_kc0zy5-VvTRRQPvpdyENDKdI-8TTnZpiTXH-IqHapMPnOuTvruSnh4ZpL4hxCTI_JvqPPC6GVaNtCMgROmz8y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：JFrog Artifactory
- **收录日期**：2025-12-12
- **PoC 状态**：Public

## 描述

JFrog Artifactory Artifact repository was exposed.

## PoC

```yaml
id: jfrog-artifactory-exposure

info:
  name: JFrog Artifactory Artifacts Exposure
  author: DhiyaneshDk
  severity: low
  description: |
    JFrog Artifactory Artifact repository was exposed.
  reference:
    - https://jfrog.com/help/r/jfrog-rest-apis/artifactory-rest-apis
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Jfrog"
  tags: artifactory,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/artifactory/api/repositories"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"key" :'
          - '"type" :'
          - '"url" :'
          - '"packageType" :'
        condition: and

      - type: word
        part: content_type
        words:
          - "application/vnd.org.jfrog.artifactory"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100f2df4a827800edd0ec24540f70797e43c86d693759463983b2886cc4b0045c0402200f83d2c22eeef8cf8f7342bc54320e3cb0e49628db1bde0871572a778e1a1e8a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jfrog-artifactory-exposure-jfrog-artifactory-artifacts-exposure.yaml`](../../pocs/2025/2025_jfrog-artifactory-exposure-jfrog-artifactory-artifacts-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jfrog-artifactory-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/jfrog-artifactory-artifacts-exposure_28304
- https://s4e.io/tools/jfrog-artifactory-artifacts-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/jfrog-artifactory-build-exposure.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/jfrog-artifactory-exposure.yaml
- https://orionx.foregenix.com/blog/jfrog-artifactory
- https://www.legitsecurity.com/blog/exposing-secrets-via-sdlc-tools-the-artifactory-case
- https://docs.jfrog.com/releases/docs/jfrog-security-advisories
- https://pentest-tools.com/vulnerabilities-exploits/jfrog-artifactory-build-exposure_28458
- https://s4e.io/tools/jfrog-artifactory-build-exposure-detection-scanner
