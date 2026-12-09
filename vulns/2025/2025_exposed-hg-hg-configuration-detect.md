---
title: 'exposed-hg: HG Configuration - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: hg
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/exposed-hg.yaml
biupoc_url: https://poc.biu.life/ti/Oxpv9xd5jMYabZupe2rkKeJ73fy9EOZypj4lxPV76b8bcEQFEh8uClJR9jdc-wYuCHenDMsPC_L9aizYqQ
references:
- https://github.com/daffainfo/my-nuclei-templates/blob/main/exposed-hg.yaml
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/exposed-hg.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
---

# exposed-hg: HG Configuration - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Oxpv9xd5jMYabZupe2rkKeJ73fy9EOZypj4lxPV76b8bcEQFEh8uClJR9jdc-wYuCHenDMsPC_L9aizYqQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：hg
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

HG configuration was detected.

## PoC

```yaml
id: exposed-hg

info:
  name: HG Configuration - Detect
  author: daffainfo
  severity: medium
  description: HG configuration was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: config,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.hg/hgrc"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "[paths]"
          - "default"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402203af5c85e57e0f6027f6529d057e797f135575f419483d0ccfd66fedaaecd58d4022049dcbefe05033a798e2de9f508de5f0684221c7dddf74b7f3b42f9bfdc91e8b7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_exposed-hg-hg-configuration-detect.yaml`](../../pocs/2025/2025_exposed-hg-hg-configuration-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/exposed-hg.yaml
- https://github.com/daffainfo/my-nuclei-templates/blob/main/exposed-hg.yaml
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/exposed-hg.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
