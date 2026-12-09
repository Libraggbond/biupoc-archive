---
title: 'shell-history: Shell History'
cve: ''
severity: 低危
type: ''
vendor: ''
product: shell history
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/shell-history.yaml
biupoc_url: https://poc.biu.life/ti/7pfD8fR0tvoZXBywNMWeCnjML2Wko2ng4V-sjhtiYxHTsurMA5A8qq81_S_B
references:
- https://github.com/pawamoy/shell-history
- https://loshadki.app/shellhistory/
- https://tratt.net/laurie/blog/2025/better_shell_history_search.html
- https://esham.io/2025/05/shell-history
- https://github.com/atuinsh/atuin
- https://github.com/ddworken/hishtory
- https://github.com/brettviren/advanced-shell-history
- https://martinheinz.dev/blog/110
- https://library.mosse-institute.com/articles/2022/06/shell-history-in-linux/shell-history-in-linux.html
- https://opensource.com/article/18/6/history-command
---

# shell-history: Shell History

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7pfD8fR0tvoZXBywNMWeCnjML2Wko2ng4V-sjhtiYxHTsurMA5A8qq81_S_B) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：shell history
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Discover history for bash, ksh, sh, and zsh

## PoC

```yaml
id: shell-history

info:
  name: Shell History
  author: pentest_swissky,geeknik
  severity: low
  description: Discover history for bash, ksh, sh, and zsh
  metadata:
    max-request: 4
  tags: misconfig,vuln

http:
  - method: GET
    max-redirects: 1
    path:
      - "{{BaseURL}}/.bash_history"
      - "{{BaseURL}}/.ksh_history"
      - "{{BaseURL}}/.sh_history"
      - "{{BaseURL}}/.zsh_history"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "mkdir "
          - "chmod "
          - "mv "
          - "nano "
          - "vim "
          - "pico "
          - "sudo "
          - "cd "
          - "cp "
          - "ps aux"
          - "ls "
          - "logout"
        condition: or

      - type: word
        part: response
        words:
          - "<?xml"
          - "<env"
          - "application/javascript"
          - "application/json"
          - "application/xml"
          - "html>"
          - "text/html"
          - "image/"
        negative: true

      - type: status
        status:
          - 200
# digest: 490a00463044022036ce7386216d3fd36d33b3a177d81187105e56dc398bb0b00750f0a75b7d048e02207275f24a37d2132f79a9d2b7218d2c2129bc998df57e316ffdf12c38226573ca:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_shell-history-shell-history.yaml`](../../pocs/2025/2025_shell-history-shell-history.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/shell-history.yaml
- https://github.com/pawamoy/shell-history
- https://loshadki.app/shellhistory/
- https://tratt.net/laurie/blog/2025/better_shell_history_search.html
- https://esham.io/2025/05/shell-history
- https://github.com/atuinsh/atuin
- https://github.com/ddworken/hishtory
- https://github.com/brettviren/advanced-shell-history
- https://martinheinz.dev/blog/110
- https://library.mosse-institute.com/articles/2022/06/shell-history-in-linux/shell-history-in-linux.html
- https://opensource.com/article/18/6/history-command
