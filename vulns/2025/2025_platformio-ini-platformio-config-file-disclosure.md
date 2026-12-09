---
title: 'platformio-ini: Platformio Config File Disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Platformio
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/platformio-ini.yaml
biupoc_url: https://poc.biu.life/ti/zsVTRuXWMUfldYtNHTIDXP1zJSmGVz1guQXnVjB6VFUe_sutHI9R-l8jWSlzNJlJedCxAto2NTyUifwqAsXscdE
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/platformio-ini.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.5.0
- https://www.scribd.com/document/750003702/nykaa
- https://blog.detectify.com/product-updates/detectify-updates-bulk-actions-improvements-and-other-features/
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.platformio.org/en/latest/projectconf/index.html
---

# platformio-ini: Platformio Config File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zsVTRuXWMUfldYtNHTIDXP1zJSmGVz1guQXnVjB6VFUe_sutHI9R-l8jWSlzNJlJedCxAto2NTyUifwqAsXscdE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Platformio
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

“platformio.ini” (Project Configuration File) was detected.

## PoC

```yaml
id: platformio-ini

info:
  name: Platformio Config File Disclosure
  author: DhiyaneshDK
  severity: low
  description: “platformio.ini” (Project Configuration File) was detected.
  reference:
    - https://docs.platformio.org/en/stable/projectconf/index.html
  metadata:
    verified: true
    max-request: 1
    google-query: inurl:"/platformio.ini"
    github-query: '[platformio] language:INI'
  tags: config,exposure,platformio,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/platformio.ini"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "[platformio]"
          - "platform ="
          - "board ="
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022024ce1600c6913b4f861566bf91089c0d8a63c8b87e5bc7e5b633808e7c9e7293022100f9186e2dd321ce752f826d6a6b2656aab6f2fd94d486cd61e7c61f84d8208601:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_platformio-ini-platformio-config-file-disclosure.yaml`](../../pocs/2025/2025_platformio-ini-platformio-config-file-disclosure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/platformio-ini.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.5.0
- https://www.scribd.com/document/750003702/nykaa
- https://blog.detectify.com/product-updates/detectify-updates-bulk-actions-improvements-and-other-features/
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.platformio.org/en/latest/projectconf/index.html
