---
title: 'server-monitor-installer: Server Monitor Installer'
cve: ''
severity: 高危
type: ''
vendor: poweradmin
product: servermonitorinstaller
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/server-monitor-installer.yaml
biupoc_url: https://poc.biu.life/ti/tmDC1-q2BFzNIuJL549H_9tv1VMbQDMB50---ZaZeoiNBEJcrOwQfeNFXBW4mktiatw8tCOoDX8Tp9jS
references:
- https://www.poweradmin.com/products/server-monitoring/downloads/
- https://docshield.tungstenautomation.com/FO/en_US/4.4.2-c5l5th79bw/help/ServerMonitor/installing_the_server_monitor.htm
- https://member.lgit.org/jreport/sendfile/help/userguide/server/content/html/install.htm
- https://apps.microsoft.com/detail/9mw8fqfm561g
- https://devnet.logianalytics.com/hc/en-us/articles/1500009742722-Installing-and-Uninstalling-Server-Monitor
- https://play.google.com/store/apps/details?id=com.cristiangno.servermonitor
- https://www.ezservermonitor.com/
- https://github.com/viral32111/ServerMonitor
- https://www.poweradmin.com/products/server-monitoring/
- https://apps.microsoft.com/detail/server-monitoring/9nmtcwlr2ms6
---

# server-monitor-installer: Server Monitor Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tmDC1-q2BFzNIuJL549H_9tv1VMbQDMB50---ZaZeoiNBEJcrOwQfeNFXBW4mktiatw8tCOoDX8Tp9jS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：servermonitorinstaller
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Server Monitor is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: server-monitor-installer

info:
  name: Server Monitor Installer
  author: tess
  severity: high
  description: Server Monitor is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:poweradmin:pa_server_monitor:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: poweradmin
    product: pa_server_monitor
    shodan-query: title:"SERVER MONITOR - Install"
  tags: misconfig,monitor,exposure,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>SERVER MONITOR - Install</title>"
          - "PHP Server Monitor - Install"
          - "install.php?action=config"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100abdb010f8f6c47972f846e90127a3cbb6c3472a8beaf1ec2ffcf6e8edc329dfc022021dcff512bb77ee019c6946e9ff888fc5dcc53646568182a8cd9a0c0538eae97:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_server-monitor-installer-server-monitor-installer.yaml`](../../pocs/2025/2025_server-monitor-installer-server-monitor-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/server-monitor-installer.yaml
- https://www.poweradmin.com/products/server-monitoring/downloads/
- https://docshield.tungstenautomation.com/FO/en_US/4.4.2-c5l5th79bw/help/ServerMonitor/installing_the_server_monitor.htm
- https://member.lgit.org/jreport/sendfile/help/userguide/server/content/html/install.htm
- https://apps.microsoft.com/detail/9mw8fqfm561g
- https://devnet.logianalytics.com/hc/en-us/articles/1500009742722-Installing-and-Uninstalling-Server-Monitor
- https://play.google.com/store/apps/details?id=com.cristiangno.servermonitor
- https://www.ezservermonitor.com/
- https://github.com/viral32111/ServerMonitor
- https://www.poweradmin.com/products/server-monitoring/
- https://apps.microsoft.com/detail/server-monitoring/9nmtcwlr2ms6
