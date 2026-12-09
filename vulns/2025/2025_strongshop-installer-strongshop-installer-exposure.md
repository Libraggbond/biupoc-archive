---
title: 'strongshop-installer: StrongShop Installer - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: strongshop installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/strongshop-installer.yaml
biupoc_url: https://poc.biu.life/ti/ykspVEPcZtUsaqIgZUzoSvTTUyL-OWERvIOpzbrGls4az26ID6lgS2iRvm5-UM278hHk6jnHMF1eY6H_OFoagL-Y
references:
- https://s4e.io/tools/strongshop-installer-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.6
---

# strongshop-installer: StrongShop Installer - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ykspVEPcZtUsaqIgZUzoSvTTUyL-OWERvIOpzbrGls4az26ID6lgS2iRvm5-UM278hHk6jnHMF1eY6H_OFoagL-Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：strongshop installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects the exposure of the StrongShop installer page, which could allow unauthorized setup or reinstallation of the application.

## PoC

```yaml
id: strongshop-installer

info:
  name: StrongShop Installer - Exposure
  author: ritikchaddha
  severity: high
  description: |
    Detects the exposure of the StrongShop installer page, which could allow unauthorized setup or reinstallation of the application.
  metadata:
    verified: true
    max-request: 1
    product: strongshop
    shodan-query: title:"StrongShop"
    fofa-query: title="StrongShop"
  tags: strongshop,installer,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/index.html"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'StrongShop'
          - 'id="install'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100a5adeef2c3792f516e10d6477773b90ac91ddf1ce78707c75bf6147932d26ae602204a039e30358e27ab90a76dfa358b59fc0e61465ee07f75342e08f7aa4d872a29:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_strongshop-installer-strongshop-installer-exposure.yaml`](../../pocs/2025/2025_strongshop-installer-strongshop-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/strongshop-installer.yaml
- https://s4e.io/tools/strongshop-installer-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.6
