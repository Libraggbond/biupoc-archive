---
title: 'ttyd-unauth: ttyd - Unauthenticated Web Terminal'
cve: ''
severity: 高危
type: ''
vendor: tsl0922
product: ttyd
published: '2026-12-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ttyd-unauth.yaml
biupoc_url: https://poc.biu.life/ti/CW3UM_ohAkwSFj97iwrWkcPfyZVocY9zxMgKybfvmLMp79blcR8B2_fnZ1cUjZGKf_G_S-sm4u2ekdpmYVnn7CWF1A
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ttyd-unauth.yaml
---

# ttyd-unauth: ttyd - Unauthenticated Web Terminal

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CW3UM_ohAkwSFj97iwrWkcPfyZVocY9zxMgKybfvmLMp79blcR8B2_fnZ1cUjZGKf_G_S-sm4u2ekdpmYVnn7CWF1A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ttyd
- **收录日期**：2026-12-08
- **PoC 状态**：Public

## 描述

ttyd shares a terminal over the web and only asks for credentials when it is started with -c (basic authentication) or -H (authentication by a reverse proxy). An exposed ttyd without them gives anyone the terminal of the command it runs, usually a shell. When the terminal is writable (the default before 1.7.4, or -W since 1.7.4), any visitor can type commands and run them on the host.

## PoC

```yaml
id: ttyd-unauth

info:
  name: ttyd - Unauthenticated Web Terminal
  author: franco944796
  severity: high
  description: |
    ttyd shares a terminal over the web and only asks for credentials when it is started with -c (basic authentication) or -H (authentication by a reverse proxy). An exposed ttyd without them gives anyone the terminal of the command it runs, usually a shell. When the terminal is writable (the default before 1.7.4, or -W since 1.7.4), any visitor can type commands and run them on the host.
  remediation: |
    Start ttyd with -c username:password or behind an authenticating reverse proxy with -H, bind it to localhost with -i lo, and do not expose it to untrusted networks.
  reference:
    - https://github.com/tsl0922/ttyd
    - https://github.com/tsl0922/ttyd/wiki/Example-Usage
  classification:
    cwe-id: CWE-306
  metadata:
    verified: true
    max-request: 1
    vendor: tsl0922
    product: ttyd
    shodan-query: http.title:"ttyd - Terminal"
    fofa-query: title="ttyd - Terminal"
  tags: ttyd,terminal,unauth,misconfig

http:
  - raw:
      - |
        GET / HTTP/1.1
        Host: {{Hostname}}

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "text/html")'
          - 'contains(body, "<title>ttyd - Terminal</title>")'
        condition: and
# digest: 4b0a00483046022100902ba487c419d6f675d9db6f53fc84c093f9832f7a7ea60e2249b3c3314c87190221008c72d4df2727168d94128118fe8e66c9afe173c962847269943e61b33d16f536:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_ttyd-unauth-ttyd-unauthenticated-web-terminal.yaml`](../../pocs/2026/2026_ttyd-unauth-ttyd-unauthenticated-web-terminal.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ttyd-unauth.yaml
