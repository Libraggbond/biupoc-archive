---
title: 'wowcms-installer: WoW CMS Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: wowcmsinstaller
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/wowcms-installer.yaml
biupoc_url: https://poc.biu.life/ti/Y0CF8xlKwjlMvBm67aVcbASPe7F1wbLu-KtuI-F38RIPOD2EzfJ8dbkgtr4wsQulNGDM5sPYU-SmKeig2Dk
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/wowcms-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://mygit.osfipin.com/release/134863012
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/WoW-CMS/BlizzCMS
---

# wowcms-installer: WoW CMS Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Y0CF8xlKwjlMvBm67aVcbASPe7F1wbLu-KtuI-F38RIPOD2EzfJ8dbkgtr4wsQulNGDM5sPYU-SmKeig2Dk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：wowcmsinstaller
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

WoW CMS is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: wowcms-installer

info:
  name: WoW CMS Installer Exposure
  author: ritikchaddha
  severity: high
  description: WoW CMS is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"WoW-CMS | Installation"
    fofa-query: title="WoW-CMS | Installation"
  tags: misconfig,wowcms,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install/index.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>WoW-CMS | Installation'
          - 'WoW-CMS installer page'
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a0047304502204af8b88ed90c7e3734698e43f4edd7c56046e00e64d6d021d9a858eaf84acbe6022100a83119cc0c990d82ed9f4459ec7264dcf9c0c135a4f863c334bc272dc29c8211:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wowcms-installer-wow-cms-installer-exposure.yaml`](../../pocs/2025/2025_wowcms-installer-wow-cms-installer-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/wowcms-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://mygit.osfipin.com/release/134863012
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/WoW-CMS/BlizzCMS
