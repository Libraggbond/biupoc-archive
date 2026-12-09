---
title: 'pagekit-installer: Pagekit Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: pagekit
product: Pagekit Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/pagekit-installer.yaml
biupoc_url: https://poc.biu.life/ti/LxBNsFEsZNjltweeyISqxt3_kRSwKsdpfK5zYk_LLD_WpJPZKrZhXgxkpprdkmPpncE0I9OYOTWxRg
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/exposures
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/misconfiguration
---

# pagekit-installer: Pagekit Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LxBNsFEsZNjltweeyISqxt3_kRSwKsdpfK5zYk_LLD_WpJPZKrZhXgxkpprdkmPpncE0I9OYOTWxRg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Pagekit Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Pagekit is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: pagekit-installer

info:
  name: Pagekit Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: Pagekit is susceptible to the Installation page exposure due to misconfiguration.
  reference:
    - https://github.com/pagekit/pagekit
  classification:
    cpe: cpe:2.3:a:pagekit:pagekit:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: pagekit
    product: pagekit
    shodan-query: title:"Pagekit Installer"
  tags: misconfig,pagekit,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/installer'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Pagekit Installer'
          - 'Connect database'
        condition: and

      - type: word
        part: header
        words:
          - 'text/html'

      - type: status
        status:
          - 200
# digest: 4a0a0047304502201c9d1cb85c45eeb397d05c0af6c26d3b17bd68177b341a957b6b9b4e66ec1cc6022100b1e65c14d0d904d37775e36683792c6b9a24a1c4e927173315667d7979868484:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_pagekit-installer-pagekit-installer-exposure.yaml`](../../pocs/2025/2025_pagekit-installer-pagekit-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/pagekit-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/exposures
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/misconfiguration
