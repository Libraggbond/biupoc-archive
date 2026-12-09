---
title: 'exposed-bitkeeper: BitKeeper Configuration - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: BitKeeper
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/exposed-bitkeeper.yaml
biupoc_url: https://poc.biu.life/ti/zYc8PQvz9MQ4AwlH-KM35Q27hFwSK7bzeDMPMZosx6tJSWB9F8myNQDUSQ2PXhQGlslz-S1qCCA_JsKwBTmpKBLFbSdZr_8
references:
- https://github.com/daffainfo/my-nuclei-templates/blob/main/exposed-bitkeeper.yaml
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/exposed-bitkeeper.yaml
- https://www.bitkeeper.org/man/config-etc.html
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/trilokdhaked/Bug-Bounty-Methodology/blob/main/Exposed%20Source%20Code.md
- https://www.scribd.com/document/750003702/nykaa
---

# exposed-bitkeeper: BitKeeper Configuration - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zYc8PQvz9MQ4AwlH-KM35Q27hFwSK7bzeDMPMZosx6tJSWB9F8myNQDUSQ2PXhQGlslz-S1qCCA_JsKwBTmpKBLFbSdZr_8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：BitKeeper
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

BitKeeper configuration was detected.

## PoC

```yaml
id: exposed-bitkeeper

info:
  name: BitKeeper Configuration - Detect
  author: daffainfo
  severity: low
  description: BitKeeper configuration was detected.
  reference:
    - https://www.bitkeeper.org/man/config-etc.html
  metadata:
    max-request: 1
  tags: config,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/BitKeeper/etc/config"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "BitKeeper configuration"
          - "logging"
          - "email"
          - "description"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022001365e1d96bfdcf4f3344237475505cbb2485ef50ce404dd3ef9745e3fe6b7e302206730b898aaeb97fa53247961c1318fc3a0bf919442c3cfe8f9664f079f4e8aa9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_exposed-bitkeeper-bitkeeper-configuration-detect.yaml`](../../pocs/2025/2025_exposed-bitkeeper-bitkeeper-configuration-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/exposed-bitkeeper.yaml
- https://github.com/daffainfo/my-nuclei-templates/blob/main/exposed-bitkeeper.yaml
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/exposed-bitkeeper.yaml
- https://www.bitkeeper.org/man/config-etc.html
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/trilokdhaked/Bug-Bounty-Methodology/blob/main/Exposed%20Source%20Code.md
- https://www.scribd.com/document/750003702/nykaa
