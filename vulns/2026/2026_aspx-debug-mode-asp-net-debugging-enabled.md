---
title: 'aspx-debug-mode: ASP.NET Debugging Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ASP.NET
published: '2026-08-18'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aspx-debug-mode.yaml
biupoc_url: https://poc.biu.life/ti/JhxpQAbjz8LX7qxjRG1_7JqTaDEZIzuUEwLaEvx408XzjEua-kQ1wWNr_FT84N4NjyLGzlPdGkwyKDBOSfjbHg
references: []
---

# aspx-debug-mode: ASP.NET Debugging Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JhxpQAbjz8LX7qxjRG1_7JqTaDEZIzuUEwLaEvx408XzjEua-kQ1wWNr_FT84N4NjyLGzlPdGkwyKDBOSfjbHg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ASP.NET
- **收录日期**：2026-08-18
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: aspx-debug-mode

info:
  name: ASP.NET Debugging Enabled
  author: dhiyaneshDk
  severity: medium
  reference:
    - https://portswigger.net/kb/issues/00100800_asp-net-debugging-enabled
  metadata:
    max-request: 1
  tags: debug,misconfig,vuln

http:
  - raw:
      - |
        DEBUG /Foobar-debug.aspx HTTP/1.1
        Host: {{Hostname}}
        Command: stop-debug
        Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8
        Content-Length: 2

    matchers:
      - type: dsl
        dsl:
          - 'len(body) == 2'
          - 'regex("^OK$", body)'
          - 'status_code == 200'
        condition: and
# digest: 4a0a004730450220495c228f5f203960a1c8bb922f923c742ff707c99254e5e319f791d2f48ed3a5022100d394dfbdcd0e5596f39cc17fc2ac1631cb41cae4858c35fea503c51714b18f61:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_aspx-debug-mode-asp-net-debugging-enabled.yaml`](../../pocs/2026/2026_aspx-debug-mode-asp-net-debugging-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aspx-debug-mode.yaml
- 无
