---
title: 'hfs-exposure: HFS Panel - Exposure'
cve: ''
severity: ''
type: ''
vendor: rejetto
product: HFS Panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/hfs-exposure.yaml
biupoc_url: https://poc.biu.life/ti/oTfHyg4P7w2ZRyz3isyt4fu6-nVgyYQgYk1JsiY5GNmAAbHMar1nEigQtz_r0ivCf7bf0U4
references:
- https://leandesign.com/cybertruck-hfs-panel-stamping/
- https://www.tesla.com/learn/superior-durability-cybertruck-hfs-hard-freaking-stainless
- https://www.capitalone.com/cars/learn/finding-the-right-car/at-tesla-hfs-is-short-for-stainless-steel/2977
- https://www.sciencedirect.com/science/article/pii/S1876139921000827
- https://pmc.ncbi.nlm.nih.gov/articles/PMC11075587/
---

# hfs-exposure: HFS Panel - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oTfHyg4P7w2ZRyz3isyt4fu6-nVgyYQgYk1JsiY5GNmAAbHMar1nEigQtz_r0ivCf7bf0U4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：HFS Panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: hfs-exposure

info:
  name: HFS Panel - Exposure
  author: tess,darses
  severity: unknown
  classification:
    cpe: cpe:2.3:a:rejetto:http_file_server:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: rejetto
    product: http_file_server
    shodan-query:
      - title:"HFS /"
      - "Set-Cookie: HFS_SID_="
      - http.favicon.hash:2124459909
  tags: misconfig,hfs,exposure,panel,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "HFS ="
          - "Build-time:"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        name: server-info
        group: 1
        regex:
          - ">HttpFileServer\\s+([\\d\\w\\.\\s]+)\\s*(随波汉化版)?</a>"

      - type: kval
        name: server-header
        part: header
        kval:
          - Server
# digest: 4a0a00473045022100807fa8c6616962fc0bf8a8e1277132d33574de5b1d3be952cb471828ebf37f69022050528e3272814579ad4e73d2c70e1d9dca5cf4f97386981709c31d27bad598cc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_hfs-exposure-hfs-panel-exposure.yaml`](../../pocs/2025/2025_hfs-exposure-hfs-panel-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/hfs-exposure.yaml
- https://leandesign.com/cybertruck-hfs-panel-stamping/
- https://www.tesla.com/learn/superior-durability-cybertruck-hfs-hard-freaking-stainless
- https://www.capitalone.com/cars/learn/finding-the-right-car/at-tesla-hfs-is-short-for-stainless-steel/2977
- https://www.sciencedirect.com/science/article/pii/S1876139921000827
- https://pmc.ncbi.nlm.nih.gov/articles/PMC11075587/
