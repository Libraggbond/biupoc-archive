---
title: 'nagios-status-page: Nagios Current Status Page - Detect'
cve: ''
severity: 中危
type: ''
vendor: nagios
product: Nagios
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/nagios-status-page.yaml
biupoc_url: https://poc.biu.life/ti/-ymv7g1RkEX5mzM21LaClBO3q9kyHAQDXgn2elNCv9TzBUlwp5t-nYKVzHIWx97z7C8huZEk6gApLtojTVNGhrgj4zmXPWs
references:
- https://www.scribd.com/document/750003702/nykaa
- https://exchange.nagios.org/directory/addons/frontends-28guis-and-clis-29/web-interfaces/nagios-status-information-28nsi-29/details
- https://support.nagios.com/forum/viewtopic.php?t=9217
- https://nagios.fedoraproject.org/nagios///cgi-bin/status.cgi?hostgroup=debuginfod_stg&style=detail&servicestatustypes=16&sorttype=2&sortoption=6
- https://library.nagios.com/docs/nagios-xi/troubleshooting/Nagios-XI-Checking-System-Status
---

# nagios-status-page: Nagios Current Status Page - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-ymv7g1RkEX5mzM21LaClBO3q9kyHAQDXgn2elNCv9TzBUlwp5t-nYKVzHIWx97z7C8huZEk6gApLtojTVNGhrgj4zmXPWs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Nagios
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Nagios current status page was detected.

## PoC

```yaml
id: nagios-status-page

info:
  name: Nagios Current Status Page - Detect
  author: dhiyaneshDk
  severity: medium
  description: Nagios current status page was detected.
  reference:
    - https://www.exploit-db.com/ghdb/6918
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 3
  tags: exposure,nagios,status,edb,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/nagios/cgi-bin/status.cgi'
      - '{{BaseURL}}/cgi-bin/nagios4/status.cgi'
      - '{{BaseURL}}/cgi-bin/nagios3/status.cgi'

    matchers:
      - type: word
        words:
          - Current Network Status
# digest: 4a0a00473045022071f8d7764fee78b9810115ce00f26d449faeb00cfa066881e105dba5b9ff9b720221008e9aaada18c9c462d34bc767e89c31bc3b7bf01f4b486853ea71d3284db1b8ce:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_nagios-status-page-nagios-current-status-page-detect.yaml`](../../pocs/2025/2025_nagios-status-page-nagios-current-status-page-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/nagios-status-page.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://exchange.nagios.org/directory/addons/frontends-28guis-and-clis-29/web-interfaces/nagios-status-information-28nsi-29/details
- https://support.nagios.com/forum/viewtopic.php?t=9217
- https://nagios.fedoraproject.org/nagios///cgi-bin/status.cgi?hostgroup=debuginfod_stg&style=detail&servicestatustypes=16&sorttype=2&sortoption=6
- https://library.nagios.com/docs/nagios-xi/troubleshooting/Nagios-XI-Checking-System-Status
