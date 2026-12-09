---
title: 'easyscripts-installer: Easyscripts Installer'
cve: ''
severity: 高危
type: ''
vendor: ''
product: easyscriptsinstaller
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/easyscripts-installer.yaml
biupoc_url: https://poc.biu.life/ti/TP7f-ztdIcge3wHUWq7BNTUWOR1GAzVgS1qVYLpHBIQhfnyRS9OGMrHy3jqcfQG0Fbafxqc
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/misconfiguration/installer/easyscripts-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?after=03c2ef23918126b24acb6ff78a6d8b9482e2af07+34
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.2
- https://biz.ht/zackytools-script-installer.html
- https://www.websiteplanet.com/web-hosting/hostway/
- https://www.hostnorth.com/hostway-hosting-review.html
---

# easyscripts-installer: Easyscripts Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TP7f-ztdIcge3wHUWq7BNTUWOR1GAzVgS1qVYLpHBIQhfnyRS9OGMrHy3jqcfQG0Fbafxqc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：easyscriptsinstaller
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Easyscripts is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: easyscripts-installer

info:
  name: Easyscripts Installer
  author: theamanrawat
  severity: high
  description: Easyscripts is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"Installer - Easyscripts"
  tags: misconfig,easyscripts,installer,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Installer - Easyscripts'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100c5740b81bf82958fdade2d27d925f2e835124cfd920af338cefbc0bbbf88548102210085f43623a19b298d7aa574891ccae7008745b1bb031edb71e207ee57f20c9c4c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_easyscripts-installer-easyscripts-installer.yaml`](../../pocs/2025/2025_easyscripts-installer-easyscripts-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/easyscripts-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/misconfiguration/installer/easyscripts-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?after=03c2ef23918126b24acb6ff78a6d8b9482e2af07+34
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.2
- https://biz.ht/zackytools-script-installer.html
- https://www.websiteplanet.com/web-hosting/hostway/
- https://www.hostnorth.com/hostway-hosting-review.html
