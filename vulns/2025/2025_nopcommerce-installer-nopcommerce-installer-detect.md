---
title: 'nopcommerce-installer: nopCommerce Installer - Detect'
cve: ''
severity: 高危
type: ''
vendor: nopcommerce
product: nopcommerce installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/nopcommerce-installer.yaml
biupoc_url: https://poc.biu.life/ti/9ZJPzxCEL3VwlnTDg_EPr5ZP8uISeVkELMAtT1-B19WGzRoQMdjpslGH0CQT-umCos8Np8fBTgBBUaX2NazbVFU
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/nopcommerce-installer.yaml
- https://docs.nopcommerce.com/en/installation-and-upgrading/installing-nopcommerce/index.html
- https://www.nopcommerce.com/download-nopcommerce
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.nopcommerce.com/en/installation-and-upgrading/installing-nopcommerce/installing-on-windows.html
- https://www.scribd.com/document/750003702/nykaa
---

# nopcommerce-installer: nopCommerce Installer - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9ZJPzxCEL3VwlnTDg_EPr5ZP8uISeVkELMAtT1-B19WGzRoQMdjpslGH0CQT-umCos8Np8fBTgBBUaX2NazbVFU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：nopcommerce installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

nopCommerce installer panel was detected.

## PoC

```yaml
id: nopcommerce-installer

info:
  name: nopCommerce Installer - Detect
  author: DhiyaneshDk
  severity: critical
  description: nopCommerce installer panel was detected.
  reference:
    - https://www.nopcommerce.com/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:H/A:H
    cvss-score: 9.4
    cwe-id: CWE-284
    cpe: cpe:2.3:a:nopcommerce:nopcommerce:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"nopCommerce Installation"
    product: nopcommerce
    vendor: nopcommerce
  tags: misconfig,nopcommerce,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'nopCommerce installation'
          - 'Store information'
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 490a004630440220122fb72631cbc566c684d4a2f84b88f60a873350f8bb71d6f955ec712aa392d202201c22f8cab5c74e4ba87c8204305c05a83bb5aa28217fafb9e3ddd74fa2505696:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_nopcommerce-installer-nopcommerce-installer-detect.yaml`](../../pocs/2025/2025_nopcommerce-installer-nopcommerce-installer-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/nopcommerce-installer.yaml
- https://docs.nopcommerce.com/en/installation-and-upgrading/installing-nopcommerce/index.html
- https://www.nopcommerce.com/download-nopcommerce
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.nopcommerce.com/en/installation-and-upgrading/installing-nopcommerce/installing-on-windows.html
- https://www.scribd.com/document/750003702/nykaa
