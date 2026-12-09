---
title: 'dwr-index-detect: DWR detect test page detection'
cve: ''
severity: 低危
type: ''
vendor: ''
product: DWR
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/dwr-index-detect.yaml
biupoc_url: https://poc.biu.life/ti/KK4ktZMrfGrWLBwDtBdouLIYx3TaIF9ra0cCrb_T_KmFezk-zoTCdXaWTsk2rhbsZgPbZiZggU6-cMva_b4
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/dwr-index-detect.yaml
- https://pentest-tools.com/vulnerabilities-exploits/dwr-detect-test-page_26992
- http://aetherlab.net/2012/09/experiences-in-pentesting-dwr/
- https://github.com/projectdiscovery/nuclei-templates/issues/11655
- https://hackerone.com/reports/214800
---

# dwr-index-detect: DWR detect test page detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KK4ktZMrfGrWLBwDtBdouLIYx3TaIF9ra0cCrb_T_KmFezk-zoTCdXaWTsk2rhbsZgPbZiZggU6-cMva_b4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：DWR
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The index contains the list of exposed Java classes. From here one can navigate to the test page of each class where every callable method is described and can be easily tested. This is a great way to find out what methods are exposed and learn how they function.

## PoC

```yaml
id: dwr-index-detect

info:
  name: DWR detect test page detection
  author: pussycat0x
  severity: low
  description: The index contains the list of exposed Java classes. From here one can navigate to the test page of each class where every callable method is described and can be easily tested. This is a great way to find out what methods are exposed and learn how they function.
  reference:
    - http://aetherlab.net/2012/09/experiences-in-pentesting-dwr/
  metadata:
    max-request: 1
    google-query: intitle:"DWR Test Index"
  tags: tech,misconfig,dwr,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}/dwr/index.html'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>DWR Test Index</title>"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100eb39700c1bb7ebb45b71726c93b7b908d6e879d83440733b9cf63db29294f6da02204fc8fc092560cb6ca7f844355034b9665e636bee4a269ab2d39cd358fd6db9c1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dwr-index-detect-dwr-detect-test-page-detection.yaml`](../../pocs/2025/2025_dwr-index-detect-dwr-detect-test-page-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/dwr-index-detect.yaml
- https://pentest-tools.com/vulnerabilities-exploits/dwr-detect-test-page_26992
- http://aetherlab.net/2012/09/experiences-in-pentesting-dwr/
- https://github.com/projectdiscovery/nuclei-templates/issues/11655
- https://hackerone.com/reports/214800
