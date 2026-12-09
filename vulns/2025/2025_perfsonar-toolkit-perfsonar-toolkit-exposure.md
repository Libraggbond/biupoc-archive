---
title: 'perfsonar-toolkit: perfSONAR Toolkit - Exposure'
cve: ''
severity: 中危
type: ''
vendor: perfsonar
product: perfSONAR Toolkit
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/perfsonar-toolkit.yaml
biupoc_url: https://poc.biu.life/ti/OulE-nBMq1P3TpvwwharE5eZd6WvEzKkmt0URfTol-KaJrgIhYaRsf-PGaJxKiTJGHXshuAKt_ub77OcO3tPs2Q
references:
- https://s4e.io/tools/perfsonar-toolkit-exposure-scanner
- https://docs.perfsonar.net/
- https://github.com/perfsonar/toolkit
- https://www.perfsonar.net/
- https://docs.perfsonar.net/install_quick_start.html
- https://docs.perfsonar.net/install_config_first_time.html
- https://learn.nsrc.org/perfsonar/how-to-configure-toolkit
- https://opensource.com/article/18/11/how-test-your-network-perfsonar
---

# perfsonar-toolkit: perfSONAR Toolkit - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OulE-nBMq1P3TpvwwharE5eZd6WvEzKkmt0URfTol-KaJrgIhYaRsf-PGaJxKiTJGHXshuAKt_ub77OcO3tPs2Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：perfSONAR Toolkit
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

perfSONAR Toolkit is exposed.

## PoC

```yaml
id: perfsonar-toolkit

info:
  name: perfSONAR Toolkit - Exposure
  author: DhiyaneshDk
  severity: medium
  description: perfSONAR Toolkit is exposed.
  reference:
    - https://www.facebook.com/photo?fbid=619180260252497&set=pcb.619180283585828
  classification:
    cpe: cpe:2.3:a:perfsonar:perfsonar:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: perfsonar
    product: perfsonar
    shodan-query: title:"perfSONAR"
  tags: misconfig,perfsonar,toolkit,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/toolkit/"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>perfSONAR Toolkit</title>'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100a4eef6ee34319f4775cfefb722a4deb2a3092d4bcee247e98e957f86c3c7985f02210080039ec3c6b80b8ce51361db3e782aa3107ed2271e80af832363af2681a9a80c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_perfsonar-toolkit-perfsonar-toolkit-exposure.yaml`](../../pocs/2025/2025_perfsonar-toolkit-perfsonar-toolkit-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/perfsonar-toolkit.yaml
- https://s4e.io/tools/perfsonar-toolkit-exposure-scanner
- https://docs.perfsonar.net/
- https://github.com/perfsonar/toolkit
- https://www.perfsonar.net/
- https://docs.perfsonar.net/install_quick_start.html
- https://docs.perfsonar.net/install_config_first_time.html
- https://learn.nsrc.org/perfsonar/how-to-configure-toolkit
- https://opensource.com/article/18/11/how-test-your-network-perfsonar
