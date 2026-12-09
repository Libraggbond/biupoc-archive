---
title: 'fastx3-gritty-unauth-rce: StarNet FastX 3 - Remote Code Execution'
cve: ''
severity: 高危
type: ''
vendor: starnet
product: fastx
published: '2026-12-04'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/fastx3-gritty-unauth-rce.yaml
biupoc_url: https://poc.biu.life/ti/Lg-PoOljcoFOT0_badojz6fb1w0-_vzKknMTzfC0c2UL3t9SB8rijcMyGZR7he7f4k43mDc6Aa1JnI3pzfdtuTGRuQKitqj2ZHGmC_HmFXtOjYB-G9APRg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/fastx3-gritty-unauth-rce.yaml
---

# fastx3-gritty-unauth-rce: StarNet FastX 3 - Remote Code Execution

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Lg-PoOljcoFOT0_badojz6fb1w0-_vzKknMTzfC0c2UL3t9SB8rijcMyGZR7he7f4k43mDc6Aa1JnI3pzfdtuTGRuQKitqj2ZHGmC_HmFXtOjYB-G9APRg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：fastx
- **收录日期**：2026-12-04
- **PoC 状态**：Public

## 描述

Affected StarNet FastX 3 builds mount the gritty web terminal on a /gritty Socket.IO namespace with no authentication handler, so any client that joins the namespace receives accept and can send a terminal event that runs arbitrary commands as the FastX service account. The template completes the Engine.IO v3 polling handshake, joins /gritty, and matches on the accept event. It never sends a terminal event and runs no command.

## PoC

```yaml
id: fastx3-gritty-unauth-rce

info:
  name: StarNet FastX 3 - Remote Code Execution
  author: bandrel
  severity: critical
  description: |
    Affected StarNet FastX 3 builds mount the gritty web terminal on a /gritty Socket.IO namespace with no authentication handler, so any client that joins the namespace receives accept and can send a terminal event that runs arbitrary commands as the FastX service account. The template completes the Engine.IO v3 polling handshake, joins /gritty, and matches on the accept event. It never sends a terminal event and runs no command.
  impact: |
    Unauthenticated attackers can run arbitrary commands on the server as the FastX service account.
  remediation: |
    Upgrade to a current FastX release. FastX 3.2.60 and later do not mount the /gritty namespace, and FastX 5 removes the terminal subsystem.
  reference:
    - https://github.com/bandrel/fastx32shell
    - https://fastx32shell.com
    - https://github.com/cloudcmd/gritty
  metadata:
    verified: true
    max-request: 3
    vendor: starnet
    product: fastx
    shodan-query: http.title:"FastX"
    fofa-query: title="FastX"
  tags: starnet,fastx,gritty,socketio,rce,unauth,vuln

http:
  - raw:
      - |
        GET /socket.io/?EIO=3&transport=polling&t=nuclei1 HTTP/1.1
        Host: {{Hostname}}
        Origin: {{RootURL}}
        Referer: {{RootURL}}/terminal/

      - |
        POST /socket.io/?EIO=3&transport=polling&sid={{sid}}&t=nuclei2 HTTP/1.1
        Host: {{Hostname}}
        Origin: {{RootURL}}
        Referer: {{RootURL}}/terminal/
        Content-Type: text/plain;charset=UTF-8

        10:40/gritty,

      - |
        GET /socket.io/?EIO=3&transport=polling&sid={{sid}}&t=nuclei3 HTTP/1.1
        Host: {{Hostname}}
        Origin: {{RootURL}}
        Referer: {{RootURL}}/terminal/

    extractors:
      - type: regex
        name: sid
        part: body_1
        group: 1
        regex:
          - '"sid"\s*:\s*"([A-Za-z0-9_-]+)"'
        internal: true

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - "status_code_1 == 200 && status_code_2 == 200 && status_code_3 == 200"

      - type: word
        part: body_3
        words:
          - '42/gritty,["accept"'
# digest: 4b0a00483046022100d9d08c50cbd80c9f119989e1e2025b0d72047588a8984d226a07b620bec507bd022100d7c14765813a7f5c549a6fcdffe5f1ce632fb77e314777320e362fe1d7d6479d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_fastx3-gritty-unauth-rce-starnet-fastx-3-remote-code-execution.yaml`](../../pocs/2026/2026_fastx3-gritty-unauth-rce-starnet-fastx-3-remote-code-execution.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/fastx3-gritty-unauth-rce.yaml
