---
title: 'photoprism-unauth-exposure: PhotoPrism - Unauthenticated Exposure'
cve: ''
severity: 高危
type: ''
vendor: photoprism
product: PhotoPrism
published: '2026-04-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/photoprism-unauth-exposure.yaml
biupoc_url: https://poc.biu.life/ti/4L09CHPMCyMmYUjk9kNKuRIas1OMbGr9w1cZOnig0vj6UiKN8kNwrcZJoNoEra-OEsAGPz-MY07t1IypoVi9ipOEPxy1-H7KDuFh_Q
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/photoprism-unauth-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/photoprism-unauthenticated-exposure_29105
- https://pentest-tools.com/vulnerabilities-exploits/photoprism-unauth-access_27293
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/23835777812
- https://cve.imfht.com/poc_detail/6640b49f02278c58bd52f23f67ed40e45d7987a2?lang=en
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/23835776508
- https://cve.imfht.com/poc_detail/6640b49f02278c58bd52f23f67ed40e45d7987a2
---

# photoprism-unauth-exposure: PhotoPrism - Unauthenticated Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4L09CHPMCyMmYUjk9kNKuRIas1OMbGr9w1cZOnig0vj6UiKN8kNwrcZJoNoEra-OEsAGPz-MY07t1IypoVi9ipOEPxy1-H7KDuFh_Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：PhotoPrism
- **收录日期**：2026-04-09
- **PoC 状态**：Public

## 描述

PhotoPrism instance is running in public mode with authentication disabled (PHOTOPRISM_AUTH_MODE=public), exposing all photos, albums, GPS locations, face recognition data, and server configuration to unauthenticated users.

## PoC

```yaml
id: photoprism-unauth-exposure

info:
  name: PhotoPrism - Unauthenticated Exposure
  author: pussycat0x
  severity: high
  description: |
    PhotoPrism instance is running in public mode with authentication disabled (PHOTOPRISM_AUTH_MODE=public), exposing all photos, albums, GPS locations, face recognition data, and server configuration to unauthenticated users.
  reference:
    - https://docs.photoprism.app/getting-started/config-options/#authentication
    - https://docs.photoprism.app/getting-started/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-306
  metadata:
    verified: true
    max-request: 1
    vendor: photoprism
    product: photoprism
    shodan-query: title:"PhotoPrism"
    fofa-query: title="PhotoPrism"
    google-query: intitle:"PhotoPrism" inurl:"/library/browse"
  tags: photoprism,exposure,unauth,misconfig

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/v1/config"

    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200

      - type: word
        part: body
        words:
          - "PhotoPrism"
          - "\"public\":true"
          - "\"authMode\":\"public\""
        condition: and

      - type: word
        part: header
        words:
          - "application/json"
# digest: 4b0a00483046022100ace9a83c9dbae9c74225452a5bc00c318ec150b5919ecb07cd6db0f47b354388022100b514a27dd31c5c6f9a7ea371ddd4396726b0174c6ec50e8065d59a3d8a20dea0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_photoprism-unauth-exposure-photoprism-unauthenticated-exposure.yaml`](../../pocs/2026/2026_photoprism-unauth-exposure-photoprism-unauthenticated-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/photoprism-unauth-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/photoprism-unauthenticated-exposure_29105
- https://pentest-tools.com/vulnerabilities-exploits/photoprism-unauth-access_27293
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/23835777812
- https://cve.imfht.com/poc_detail/6640b49f02278c58bd52f23f67ed40e45d7987a2?lang=en
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/23835776508
- https://cve.imfht.com/poc_detail/6640b49f02278c58bd52f23f67ed40e45d7987a2
