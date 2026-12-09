---
title: 'wiki-js-installer: Wiki.js Setup - Exposure'
cve: ''
severity: 高危
type: ''
vendor: requarks
product: Wiki.js
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/wiki-js-installer.yaml
biupoc_url: https://poc.biu.life/ti/6eLSuhkxl4ActsCCS3mm6iIEmYRXjrRmQvrPkr6rRwIM3tTE3S46FfjnznDqQDvzwpaxTJMlqErGCEV4kU3xh6n7
references:
- https://s4e.io/tools/wiki-js-installation-page-exposure-scanner
- https://mygit.osfipin.com/release/157148884
- https://docs.requarks.io/install
- https://js.wiki/get-started
- https://docs.requarks.io/install/config
- https://github.com/requarks/wiki/discussions/5861
---

# wiki-js-installer: Wiki.js Setup - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6eLSuhkxl4ActsCCS3mm6iIEmYRXjrRmQvrPkr6rRwIM3tTE3S46FfjnznDqQDvzwpaxTJMlqErGCEV4kU3xh6n7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Wiki.js
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for the presence of a Wiki.js Setup Page.

## PoC

```yaml
id: wiki-js-installer

info:
  name: Wiki.js Setup - Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    Checks for the presence of a Wiki.js Setup Page.
  classification:
    cpe: cpe:2.3:a:requarks:wiki.js:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: requarks
    product: wiki.js
    shodan-query: title:"Wiki.js Setup"
  tags: install,wiki-js,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Wiki.js Setup</title>"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502201bf8eaafc7573e7b1e4bef18d75defe37c608dc33761d42a44914dff8193f566022100ec790153693db777ba51f0aa1cbffce26a3fcecdef8078b41b28c4df8b7a45e6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wiki-js-installer-wiki-js-setup-exposure.yaml`](../../pocs/2025/2025_wiki-js-installer-wiki-js-setup-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/wiki-js-installer.yaml
- https://s4e.io/tools/wiki-js-installation-page-exposure-scanner
- https://mygit.osfipin.com/release/157148884
- https://docs.requarks.io/install
- https://js.wiki/get-started
- https://docs.requarks.io/install/config
- https://github.com/requarks/wiki/discussions/5861
