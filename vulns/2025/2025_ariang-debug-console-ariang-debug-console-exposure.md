---
title: 'ariang-debug-console: AriaNg Debug Console - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ariang debug console
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ariang-debug-console.yaml
biupoc_url: https://poc.biu.life/ti/TUxJItN96nfqH4x50MMaMK2zS0RpJRC0xAGDPiWojwt1vH5e18e_wPndqNt7RNYNvkmeLV3d7kHmKGRgWRVdl8TQ7alW
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/ariang-debug-console.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.2
- https://github.com/mayswind/AriaNg/blob/master/src/views/settings-ariang.html
- https://github.com/mayswind/AriaNg
- https://tool.aoaostar.com/aria2
- https://blog.csdn.net/gitblog_01057/article/details/151602459
- https://raw.githubusercontent.com/mayswind/AriaNg/master/src/langs/zh_Hans.txt
- https://github.com/mayswind/AriaNg-DailyBuild/blob/master/index.html
---

# ariang-debug-console: AriaNg Debug Console - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TUxJItN96nfqH4x50MMaMK2zS0RpJRC0xAGDPiWojwt1vH5e18e_wPndqNt7RNYNvkmeLV3d7kHmKGRgWRVdl8TQ7alW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ariang debug console
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects the presence of AriaNg Debug Console exposure

## PoC

```yaml
id: ariang-debug-console

info:
  name: AriaNg Debug Console - Exposure
  author: DhiyaneshDk
  severity: medium
  description: |
    Detects the presence of AriaNg Debug Console exposure
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Ariang"
  tags: exposure,ariang,debug,console,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2
    matchers:
      - type: word
        part: body
        words:
          - "AriaNg Debug Console"
          - "'Downloading'"
        condition: and
# digest: 4b0a00483046022100d5a89f03bae289a6737476dffb29f02398ba9d417263bf7a7831b4f2bd9cf62b022100ef4e09ef643a4065ddd4302ea8a880be154ea9b1b1d64a9790859b763d9155dc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ariang-debug-console-ariang-debug-console-exposure.yaml`](../../pocs/2025/2025_ariang-debug-console-ariang-debug-console-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ariang-debug-console.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/ariang-debug-console.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.2
- https://github.com/mayswind/AriaNg/blob/master/src/views/settings-ariang.html
- https://github.com/mayswind/AriaNg
- https://tool.aoaostar.com/aria2
- https://blog.csdn.net/gitblog_01057/article/details/151602459
- https://raw.githubusercontent.com/mayswind/AriaNg/master/src/langs/zh_Hans.txt
- https://github.com/mayswind/AriaNg-DailyBuild/blob/master/index.html
