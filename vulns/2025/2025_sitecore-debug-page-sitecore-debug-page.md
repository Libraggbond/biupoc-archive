---
title: 'sitecore-debug-page: SiteCore Debug Page'
cve: ''
severity: 低危
type: ''
vendor: sitecore
product: sitecore
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sitecore-debug-page.yaml
biupoc_url: https://poc.biu.life/ti/XtiEF3o5Q19x4bLYwTcZhls99qSxXjhtu0V_OrXzWkR_dzwXeehS05vYlD5VSB117Ryc-auZtSFzDQ
references:
- https://www.tenable.com/plugins/was/115097
- https://doc.sitecore.com/personalize/en/users/sitecore-personalize/use-debug-mode-in-sitecore-personalize.html
- https://doc.sitecore.com/xp/en/developers/speak/90/speak/using-sc_debug.html
- https://sitecore.stackexchange.com/questions/12020/sitecore-debug-mode
- https://www.tenable.com/plugins/pipeline/issues/208830
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/sitecore-debug-page.yaml
---

# sitecore-debug-page: SiteCore Debug Page

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XtiEF3o5Q19x4bLYwTcZhls99qSxXjhtu0V_OrXzWkR_dzwXeehS05vYlD5VSB117Ryc-auZtSFzDQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：sitecore
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SiteCore debug page is exposed.

## PoC

```yaml
id: sitecore-debug-page

info:
  name: SiteCore Debug Page
  author: dhiyaneshDK
  severity: low
  description: SiteCore debug page is exposed.
  metadata:
    max-request: 1
    shodan-query: http.title:"Welcome to Sitecore"
  tags: debug,sitecore,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/sitecore/'"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'extranet\Anonymous'

      - type: status
        status:
          - 404
# digest: 490a004630440220115e7ee9ba1ece2372daf20dbbe9d8a4dd87285313e43455aeb6c5366d62b0ba02207611bf72be149fa1eb94a4272560257ea97f47737deb6c781acb8a9988bd2204:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sitecore-debug-page-sitecore-debug-page.yaml`](../../pocs/2025/2025_sitecore-debug-page-sitecore-debug-page.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sitecore-debug-page.yaml
- https://www.tenable.com/plugins/was/115097
- https://doc.sitecore.com/personalize/en/users/sitecore-personalize/use-debug-mode-in-sitecore-personalize.html
- https://doc.sitecore.com/xp/en/developers/speak/90/speak/using-sc_debug.html
- https://sitecore.stackexchange.com/questions/12020/sitecore-debug-mode
- https://www.tenable.com/plugins/pipeline/issues/208830
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/sitecore-debug-page.yaml
