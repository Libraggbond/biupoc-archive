---
title: 'zm-system-log-detect: zm-system-log-detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: zm-system-log-detect
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/zm-system-log-detect.yaml
biupoc_url: https://poc.biu.life/ti/rOWfwh4mE2nXbiFT4C6-IKLzGv277kJe79aM0ul3HXaptqEZ2yv7_nM1nXHZ2-lFjg
references:
- https://github.com/SumedhDawadi/Custom-Nuclei-Template/blob/master/zm-system-log-detect-1.yaml
- https://github.com/SumedhDawadi/Custom-Nuclei-Template/blob/master/zm-system-log-detect-2.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.4.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/logs/zm-system-log-detect.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/bugs.txt
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/all.txt
---

# zm-system-log-detect: zm-system-log-detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rOWfwh4mE2nXbiFT4C6-IKLzGv277kJe79aM0ul3HXaptqEZ2yv7_nM1nXHZ2-lFjg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：zm-system-log-detect
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Zm system log file exposed.

## PoC

```yaml
id: zm-system-log-detect

info:
  name: zm-system-log-detect
  author: pussycat0x
  severity: low
  description: Zm system log file exposed.
  reference:
    - https://www.exploit-db.com/ghdb/6926
  metadata:
    max-request: 2
  tags: logs,zm,exposure,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/?view=log"
      - "{{BaseURL}}/zm/?view=log"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<title>ZM - System Log</title>"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100bd7756ed3a038359e6280a1d29cea9bd00bc17103649499ca1502699a0b390a602210090b8608d3e41aaf1c15c048ebb6ca078ec8f8680702f8c50b98f394862e33b8a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_zm-system-log-detect-zm-system-log-detect.yaml`](../../pocs/2025/2025_zm-system-log-detect-zm-system-log-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/zm-system-log-detect.yaml
- https://github.com/SumedhDawadi/Custom-Nuclei-Template/blob/master/zm-system-log-detect-1.yaml
- https://github.com/SumedhDawadi/Custom-Nuclei-Template/blob/master/zm-system-log-detect-2.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.4.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/logs/zm-system-log-detect.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/bugs.txt
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/all.txt
