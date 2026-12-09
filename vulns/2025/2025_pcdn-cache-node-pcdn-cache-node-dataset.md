---
title: 'pcdn-cache-node: PCDN Cache Node Dataset'
cve: ''
severity: 低危
type: ''
vendor: cache-base_project
product: pcdn-cache-node
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/pcdn-cache-node.yaml
biupoc_url: https://poc.biu.life/ti/7D64YcUTk1I3k4ovU-LdkzVkL61pxOYqfpdGn22klnICfDRzZEYog1Jha0SY4y__4OcAQ8uUctseGCHy
references:
- https://s4e.io/tools/pcdn-cache-node-dataset-exposure-detection-scanner
- https://www.redpacketsecurity.com/shodan-dorks-dorks-for-shodan-a-powerful-tool-used-to-search-for-internet-connected-devices/
- https://github.com/nullfuzz-pentest/shodan-dorks/blob/main/README.md
- https://arxiv.org/html/2603.03938v1
- https://github.com/cacheMon/cache_dataset
- https://www.macrometa.com/docs/pCDN
- https://medium.com/@knownsec404team/uncontrolled-pcdn-observation-and-case-analysis-of-the-current-state-of-pcdn-technology-aac6ad048411
---

# pcdn-cache-node: PCDN Cache Node Dataset

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7D64YcUTk1I3k4ovU-LdkzVkL61pxOYqfpdGn22klnICfDRzZEYog1Jha0SY4y__4OcAQ8uUctseGCHy) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：pcdn-cache-node
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

PCDN Cache Node dataset is exposed.

## PoC

```yaml
id: pcdn-cache-node

info:
  name: PCDN Cache Node Dataset
  author: DhiyaneshDk
  severity: low
  description: PCDN Cache Node dataset is exposed.
  classification:
    cpe: cpe:2.3:a:cache-base_project:cache-base:*:*:*:*:node.js:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: cache-base_project
    product: cache-base
    shodan-query: title:"PCDN Cache Node Dataset"
  tags: node,pcdn,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Bandwidth"
          - "ReportEventID"
          - "ReadDiskDuration"
        condition: and

      - type: word
        part: header
        words:
          - "application/json"

      - type: status
        status:
          - 200
# digest: 490a00463044022037b284605dd36cddc597b5cc11ce53b724c040555320884caa8a06d0405b69c3022032a5225fcaa8bb35cbc6fe99421112d5259e4ea5f635b5f541a51d880ace902f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_pcdn-cache-node-pcdn-cache-node-dataset.yaml`](../../pocs/2025/2025_pcdn-cache-node-pcdn-cache-node-dataset.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/pcdn-cache-node.yaml
- https://s4e.io/tools/pcdn-cache-node-dataset-exposure-detection-scanner
- https://www.redpacketsecurity.com/shodan-dorks-dorks-for-shodan-a-powerful-tool-used-to-search-for-internet-connected-devices/
- https://github.com/nullfuzz-pentest/shodan-dorks/blob/main/README.md
- https://arxiv.org/html/2603.03938v1
- https://github.com/cacheMon/cache_dataset
- https://www.macrometa.com/docs/pCDN
- https://medium.com/@knownsec404team/uncontrolled-pcdn-observation-and-case-analysis-of-the-current-state-of-pcdn-technology-aac6ad048411
