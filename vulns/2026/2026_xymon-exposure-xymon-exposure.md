---
title: 'xymon-exposure: Xymon - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: xymon exposure
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/xymon-exposure.yaml
biupoc_url: https://poc.biu.life/ti/ZxMA_1pf_b9vYYs7Cr2a9SKouONHX9AJgSCQEyV511w7WmK1ezDpb-TUYV7Ad0yt
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/xymon-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/xymon-exposure_28716
- https://nvd.nist.gov/vuln/detail/CVE-2016-2055
- https://security.snyk.io/vuln/SNYK-UNMANAGED-XYMON-2380537
- https://xymon.sourceforge.io/
- https://www.rapid7.com/db/modules/auxiliary/gather/xymon_info/
- https://xymon.sourceforge.io/xymon/help/xymon-tips.html
---

# xymon-exposure: Xymon - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZxMA_1pf_b9vYYs7Cr2a9SKouONHX9AJgSCQEyV511w7WmK1ezDpb-TUYV7Ad0yt) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：xymon exposure
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected the exposure of the Xymon monitoring system interface.

## PoC

```yaml
id: xymon-exposure

info:
  name: Xymon - Exposure
  author: theamanrawat
  severity: low
  description: |
    Detected the exposure of the Xymon monitoring system interface.
  reference:
    - https://xymon.com/
  metadata:
    shodan-query: http.title:"Xymon"
  tags: xymon,exposure,monitoring,panel,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/xymon/"
      - "{{BaseURL}}/xymon-se/xymon/"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Xymon"
          - "xymon-se"
          - "xymon-cgi"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 490a0046304402207a7edd352ca4b3bed689a3ccfa136f959f33898c73745f341923a380dc147a82022061c17a38036cc815634f0f4b8d3486e128ab7d2a314fedff59678929aa735c69:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_xymon-exposure-xymon-exposure.yaml`](../../pocs/2026/2026_xymon-exposure-xymon-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/xymon-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/xymon-exposure_28716
- https://nvd.nist.gov/vuln/detail/CVE-2016-2055
- https://security.snyk.io/vuln/SNYK-UNMANAGED-XYMON-2380537
- https://xymon.sourceforge.io/
- https://www.rapid7.com/db/modules/auxiliary/gather/xymon_info/
- https://xymon.sourceforge.io/xymon/help/xymon-tips.html
