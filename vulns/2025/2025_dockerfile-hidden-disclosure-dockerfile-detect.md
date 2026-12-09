---
title: 'dockerfile-hidden-disclosure: Dockerfile - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Dockerfile
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/dockerfile-hidden-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/kx65ZgplDLnKT2OSdvLHPDEDlPfzrA5Gx4kSCgQtghjbez78LnBBLgsMZPW2tsd_9bcjSjXBSEQ3iUiUHgahkmk9
references:
- https://www.akto.io/test/dockerfile-hidden-disclosure
- https://github.com/0xmaximus/final_freaking_nuclei_templates
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/bugs.txt
- https://github.com/0xmaximus/final_freaking_nuclei_templates/tree/main/b-disclosure
- https://www.scribd.com/document/750003702/nykaa
---

# dockerfile-hidden-disclosure: Dockerfile - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kx65ZgplDLnKT2OSdvLHPDEDlPfzrA5Gx4kSCgQtghjbez78LnBBLgsMZPW2tsd_9bcjSjXBSEQ3iUiUHgahkmk9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Dockerfile
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Dockerfile was detected.

## PoC

```yaml
id: dockerfile-hidden-disclosure

info:
  name: Dockerfile - Detect
  author: dhiyaneshDk
  severity: medium
  description: Dockerfile was detected.
  reference:
    - https://github.com/detectify/ugly-duckling/blob/master/modules/crowdsourced/dockerfile-hidden-disclosure.json
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-552
  metadata:
    max-request: 3
  tags: exposure,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.dockerfile"
      - "{{BaseURL}}/.Dockerfile"
      - "{{BaseURL}}/Dockerfile"

    matchers-condition: and
    matchers:
      - type: regex
        regex:
          - '^(?:FROM(?:CACHE)?|RUN|ADD|WORKDIR|ENV|EXPOSE|\#)\s+[ -~]+'
        part: body

      - type: status
        status:
          - 200

      - type: word
        part: header
        words:
          - "text/html"
        negative: true
# digest: 4b0a00483046022100d179462f21b992a9c0d30b03b74c08de0446097b68015ef3811dabe2747471dc022100b87d4751722e876ac16753a3cc179d0d8fe267c2757ec6c71bd00fc8130f50f6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dockerfile-hidden-disclosure-dockerfile-detect.yaml`](../../pocs/2025/2025_dockerfile-hidden-disclosure-dockerfile-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/dockerfile-hidden-disclosure.yaml
- https://www.akto.io/test/dockerfile-hidden-disclosure
- https://github.com/0xmaximus/final_freaking_nuclei_templates
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/bugs.txt
- https://github.com/0xmaximus/final_freaking_nuclei_templates/tree/main/b-disclosure
- https://www.scribd.com/document/750003702/nykaa
