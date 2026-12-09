---
title: 'avideo-install: AVideo Installer - Detect'
cve: ''
severity: 高危
type: ''
vendor: wwbn
product: AVideo Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/avideo-install.yaml
biupoc_url: https://poc.biu.life/ti/ZlXBKgKZFg8Kn5m968LrOtrwBlzYOwjcWDVepBaj6HTxyl72dZ8NfGVzj80oKmaaQpHIqcX-6lYMdg
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/WWBN/AVideo
- https://github.com/WWBN/AVideo/wiki/How-To-Install-a-new-Plugin
- https://www.avideo.com/
- https://github.com/WWBN/AVideo/wiki/AVideo-Platform-Admin-Manual
- https://chocapikk.com/posts/2025/avideo-security-vulnerabilities/
- https://cube01.io/blog/Avideo-Remote-Code-Execution.html
- https://www.linuxbabe.com/ubuntu/install-avideo-youphptube-ubuntu-20-04-server
- https://github.com/WWBN/AVideo/wiki/Set-up-my-own-Stream-Server
- https://tutorials.avideo.com/
---

# avideo-install: AVideo Installer - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZlXBKgKZFg8Kn5m968LrOtrwBlzYOwjcWDVepBaj6HTxyl72dZ8NfGVzj80oKmaaQpHIqcX-6lYMdg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：AVideo Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

AVideo installer panel was detected.shodan: http.title:"AVideo"fofa: "AVideo"

## PoC

```yaml
id: avideo-install

info:
  name: AVideo Installer - Detect
  author: ritikchaddha
  severity: high
  description: AVideo installer panel was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:H/A:L
    cvss-score: 8.2
    cwe-id: CWE-459
    cpe: cpe:2.3:a:wwbn:avideo:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"AVideo"
    fofa-query: "AVideo"
    product: avideo
    vendor: wwbn
  tags: panel,install,avideo,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/index.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>Install AVideo</title>'

      - type: word
        part: body
        negative: true
        words:
          - 'Your system is installed, remove the'

      - type: status
        status:
          - 200
# digest: 490a004630440220389ef5da58dc98feddc942acb18c9e21343e8e03d8ee752e5b0adbf4e3bf44f2022048b03b2b51d3dc7beeec55041edf56716b01eda60a941f73f7898f92409ce1f8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_avideo-install-avideo-installer-detect.yaml`](../../pocs/2025/2025_avideo-install-avideo-installer-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/avideo-install.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/WWBN/AVideo
- https://github.com/WWBN/AVideo/wiki/How-To-Install-a-new-Plugin
- https://www.avideo.com/
- https://github.com/WWBN/AVideo/wiki/AVideo-Platform-Admin-Manual
- https://chocapikk.com/posts/2025/avideo-security-vulnerabilities/
- https://cube01.io/blog/Avideo-Remote-Code-Execution.html
- https://www.linuxbabe.com/ubuntu/install-avideo-youphptube-ubuntu-20-04-server
- https://github.com/WWBN/AVideo/wiki/Set-up-my-own-Stream-Server
- https://tutorials.avideo.com/
