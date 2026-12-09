---
title: 'lesshst-history: Less History - File Disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Less History
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/less-history.yaml
biupoc_url: https://poc.biu.life/ti/CF_O2eoxUCpC8-tvcF0obOIutdkjwI6yacla7lnYrxL3zgw3odXJNbA-FK76zDWjl3j8BK9aOQhy2e3EUHDno0Q
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/lesshst-history.yaml
- https://0day.work/files-on-web-servers-part-i-history-files/
- https://www.scribd.com/document/750003702/nykaa
- https://fileinfo.com/extension/lesshst
- https://askubuntu.com/questions/386311/how-can-i-stop-less-from-storing-history
- https://unix.stackexchange.com/questions/246630/where-does-less-store-history-of-search-patterns
- https://stackoverflow.com/questions/26198926/why-does-lesshst-keep-showing-up-in-my
---

# lesshst-history: Less History - File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CF_O2eoxUCpC8-tvcF0obOIutdkjwI6yacla7lnYrxL3zgw3odXJNbA-FK76zDWjl3j8BK9aOQhy2e3EUHDno0Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Less History
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

LESSHST file is a Less History File. LESSHST file is a Less History File. Less is a terminal pager program on Unix, Windows, and Unix-like systems used to view (but not change) the contents of a text file one screen at a time.

## PoC

```yaml
id: lesshst-history

info:
  name: Less History - File Disclosure
  author: kazet
  severity: low
  description: |
    LESSHST file is a Less History File. LESSHST file is a Less History File. Less is a terminal pager program on Unix, Windows, and Unix-like systems used to view (but not change) the contents of a text file one screen at a time.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"lesshst"
  tags: misconfig,disclosure,config,files,vuln

http:
  - method: GET
    max-redirects: 1
    path:
      - "{{BaseURL}}/.lesshst"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - ".less-history-file:"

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
# digest: 4b0a00483046022100b136c5ea476fb7fd4eaae46bf87ff335549f89003ddb0628d0220efa196110f8022100ea7fb1cec4a2515bdded5c558a75f84365954bf9fe66418601f4c6988c672132:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_lesshst-history-less-history-file-disclosure.yaml`](../../pocs/2025/2025_lesshst-history-less-history-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/less-history.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/lesshst-history.yaml
- https://0day.work/files-on-web-servers-part-i-history-files/
- https://www.scribd.com/document/750003702/nykaa
- https://fileinfo.com/extension/lesshst
- https://askubuntu.com/questions/386311/how-can-i-stop-less-from-storing-history
- https://unix.stackexchange.com/questions/246630/where-does-less-store-history-of-search-patterns
- https://stackoverflow.com/questions/26198926/why-does-lesshst-keep-showing-up-in-my
