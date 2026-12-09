---
title: 'openemr-detect: OpenEMR Product Registration Panel - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: OpenEMR
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/openemr-detect.yaml
biupoc_url: https://poc.biu.life/ti/rS_bzYMut4B0CnFzxCKrCEOahLfzHH-_dDorxo097jCk7qEJr0Y-k6BEbPSEsruXoNyfaQEPgOgybHwtM5R8lVGYytK3HM9DGTJRLQkg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/openemr-detect.yaml
- https://github.com/ping-0day/templates/blob/main/openemr-workflow.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/commits?after=e61f2c53f9f09a8e724eb7369e5511648af46e73+34
- https://www.ddosi.org/one-fox-v5/
- https://github.com/openemr/openemr
---

# openemr-detect: OpenEMR Product Registration Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rS_bzYMut4B0CnFzxCKrCEOahLfzHH-_dDorxo097jCk7qEJr0Y-k6BEbPSEsruXoNyfaQEPgOgybHwtM5R8lVGYytK3HM9DGTJRLQkg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：OpenEMR
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

OpenEMR Product Registration panel was detected.fofa: app="OpenEMR"shodan: http.html:"OpenEMR"

## PoC

```yaml
id: openemr-detect

info:
  name: OpenEMR Product Registration Panel - Detect
  author: pussycat0x
  severity: info
  verified: true
  description: |-
    OpenEMR Product Registration panel was detected.
    fofa: app="OpenEMR"
    shodan: http.html:"OpenEMR"
  tags: panel,openemr
  created: 2023/06/17

rules:
  r0:
    request:
      method: GET
      path: /interface/login/login.php?site=default
    expression: |
      response.status == 200 && 
      response.body.bcontains(b'"title":"OpenEMR Product Registration"')
expression: r0()
```

独立文件：[`pocs/2025/2025_openemr-detect-openemr-product-registration-panel-detect.yaml`](../../pocs/2025/2025_openemr-detect-openemr-product-registration-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/openemr-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/openemr-detect.yaml
- https://github.com/ping-0day/templates/blob/main/openemr-workflow.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/commits?after=e61f2c53f9f09a8e724eb7369e5511648af46e73+34
- https://www.ddosi.org/one-fox-v5/
- https://github.com/openemr/openemr
