---
title: 'mongodb-info-enum: MongoDB Information - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: mongodb
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/mongodb-info-enum.yaml
biupoc_url: https://poc.biu.life/ti/ldT1XJdXa3Lg9Wt1ywviGSUYn9BuY14IfOUIWsrCB_AhAOwEOLUlRzz3Yqwlc_L_-bTmMcsGsbTu58PLEMvXpYUpgw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/network/enumeration/mongodb-info-enum.yaml
- https://s4e.io/tools/mongodb-information-enumeration-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/issues/6746
- https://nmap.org/nsedoc/scripts/mongodb-info.html
- https://github.com/projectdiscovery/nuclei-templates/releases
---

# mongodb-info-enum: MongoDB Information - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ldT1XJdXa3Lg9Wt1ywviGSUYn9BuY14IfOUIWsrCB_AhAOwEOLUlRzz3Yqwlc_L_-bTmMcsGsbTu58PLEMvXpYUpgw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：mongodb
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

MongoDB build and server information was detected.

## PoC

```yaml
id: mongodb-info-enum

info:
  name: MongoDB Information - Detect
  author: pussycat0x
  severity: info
  description: |-
    MongoDB build and server information was detected.
  reference:
    - https://nmap.org/nsedoc/scripts/mongodb-info.html
  tags: network,mongodb,enum
  created: 2024/01/05

set:
  hostname: request.url.host
  host: request.url.domain
rules:
  r0:
    request:
      type: tcp
      host: "{{host}}:27017"
      data: "3b0000003c300000ffffffffd40700000000000061646d696e2e24636d640000000000ffffffff14000000106275696c64696e666f000100000000"
      data-type: hex
    expression: response.raw.ibcontains(b'version') && response.raw.ibcontains(b'maxBsonObjectSize')
expression: r0()
```

独立文件：[`pocs/2025/2025_mongodb-info-enum-mongodb-information-detect.yaml`](../../pocs/2025/2025_mongodb-info-enum-mongodb-information-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/mongodb-info-enum.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/network/enumeration/mongodb-info-enum.yaml
- https://s4e.io/tools/mongodb-information-enumeration-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/issues/6746
- https://nmap.org/nsedoc/scripts/mongodb-info.html
- https://github.com/projectdiscovery/nuclei-templates/releases
