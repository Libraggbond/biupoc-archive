---
title: 'darkstat-detect: Detect Darkstat Reports'
cve: ''
severity: 高危
type: ''
vendor: ''
product: darkstat detect
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/darkstat-detect.yaml
biupoc_url: https://poc.biu.life/ti/CG60mra19EIDVzF9IdiS9EbiMLDSG5o9WRFBbeCkEhiR4dZ4JN9Xieq1RrfsbC6NGMDiazi3Bw
references:
- https://github.com/geeknik/the-nuclei-templates/blob/main/darkstat-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/logs/darkstat-detect.yaml
- https://github.com/NightRang3r/misc_nuclei_templates/blob/main/darkstat-detect.yaml
- https://github.com/CharanRayudu/Custom-Nuclei-Templates/blob/main/darkstat-detect.yaml
- https://github.com/damon-sec/Nuclei-templates-Collection/blob/main/darkstat-detect.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/darkstat-detect%20-1.yaml
- https://s4e.io/tools/darkstat-exposure-scanner
---

# darkstat-detect: Detect Darkstat Reports

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CG60mra19EIDVzF9IdiS9EbiMLDSG5o9WRFBbeCkEhiR4dZ4JN9Xieq1RrfsbC6NGMDiazi3Bw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：darkstat detect
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Darkstat captures network traffic, calculates statistics about usage, and serves reports over HTTP

## PoC

```yaml
id: darkstat-detect

info:
  name: Detect Darkstat Reports
  author: geeknik
  severity: high
  description: Darkstat captures network traffic, calculates statistics about usage, and serves reports over HTTP
  reference:
    - https://unix4lyfe.org/darkstat/
  metadata:
    max-request: 2
  tags: darkstat,logs,exposure,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/darkstat/"

    # FYI, the default port for darkstat is 666
    matchers-condition: and
    matchers:
      - type: regex
        part: header
        regex:
          - "[Ss]erver: darkstat.*"

      - type: word
        part: body
        words:
          - "darkstat"
          - "<title>Graphs"
          - "Measuring for"
          - "hosts</a>"
        condition: and

    extractors:
      - type: kval
        part: header
        kval:
          - server
# digest: 4a0a0047304502203d688097e86c9681abd48be9f13021e547662be81c58f73d9d0e3c953f86b2be022100f81d268bbf0ae2f4006db0ea115f57f14c0b43d08be7ba4121b50c6164b12554:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_darkstat-detect-detect-darkstat-reports.yaml`](../../pocs/2025/2025_darkstat-detect-detect-darkstat-reports.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/darkstat-detect.yaml
- https://github.com/geeknik/the-nuclei-templates/blob/main/darkstat-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/logs/darkstat-detect.yaml
- https://github.com/NightRang3r/misc_nuclei_templates/blob/main/darkstat-detect.yaml
- https://github.com/CharanRayudu/Custom-Nuclei-Templates/blob/main/darkstat-detect.yaml
- https://github.com/damon-sec/Nuclei-templates-Collection/blob/main/darkstat-detect.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/darkstat-detect%20-1.yaml
- https://s4e.io/tools/darkstat-exposure-scanner
