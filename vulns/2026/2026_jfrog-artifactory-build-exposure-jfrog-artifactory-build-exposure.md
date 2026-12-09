---
title: 'jfrog-artifactory-build-exposure: JFrog Artifactory Build - Exposure'
cve: ''
severity: 中危
type: ''
vendor: jfrog
product: JFrog Artifactory
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/jfrog-artifactory-build-exposure.yaml
biupoc_url: https://poc.biu.life/ti/KfEh4XNUQ6yF4a-T04VJ5dZKPm-fVqT78nV0tD2zUHuIkTNhFOTx_nyEc_suOQFvL-9_uIjNhnclcL6E5Ninyna2U_oh8O3UYm8_OA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/jfrog-artifactory-build-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/jfrog-artifactory-build-exposure_28458
- https://s4e.io/tools/jfrog-artifactory-build-exposure-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.7
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://cve.imfht.com/poc_detail/00c6fe93b4c9bd8d9a6b4f0030ba26b44ffc1ae6
---

# jfrog-artifactory-build-exposure: JFrog Artifactory Build - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KfEh4XNUQ6yF4a-T04VJ5dZKPm-fVqT78nV0tD2zUHuIkTNhFOTx_nyEc_suOQFvL-9_uIjNhnclcL6E5Ninyna2U_oh8O3UYm8_OA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：JFrog Artifactory
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detected exposure of build information in JFrog Artifactory via unauthenticated API endpoints. Access to these endpoints may disclose sensitive data such as build names, numbers, CI/CD pipeline details, artifact paths, and internal infrastructure information.

## PoC

```yaml
id: jfrog-artifactory-build-exposure

info:
  name: JFrog Artifactory Build - Exposure
  author: theamanrawat
  severity: medium
  description: |
    Detected exposure of build information in JFrog Artifactory via unauthenticated API endpoints. Access to these endpoints may disclose sensitive data such as build names, numbers, CI/CD pipeline details, artifact paths, and internal infrastructure information.
  reference:
    - https://jfrog.com/help/r/jfrog-rest-apis/builds
    - https://jfrog.com/artifactory/
  metadata:
    verified: true
    max-request: 1
    shodan-query: 'http.title:"Artifactory"'
    fofa-query: 'title="Artifactory"'
  tags: jfrog,artifactory,exposure,misconfig,cicd,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/artifactory/api/build"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"builds"'
          - '"uri"'
          - '"lastStarted"'
        condition: and

      - type: word
        part: content_type
        words:
          - "application/json"
          - "application/vnd.org.jfrog"
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a004730450220475e5dfde4cb291bcfb197fc5ca26b7014294d4f87ec91502394f98152dcbd95022100d18ea931d7cb02223aa059d016324e0d69babd3500d9d47dd85b2aebb0726639:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_jfrog-artifactory-build-exposure-jfrog-artifactory-build-exposure.yaml`](../../pocs/2026/2026_jfrog-artifactory-build-exposure-jfrog-artifactory-build-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/jfrog-artifactory-build-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/jfrog-artifactory-build-exposure_28458
- https://s4e.io/tools/jfrog-artifactory-build-exposure-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.7
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://cve.imfht.com/poc_detail/00c6fe93b4c9bd8d9a6b4f0030ba26b44ffc1ae6
