---
title: 'webcalendar-install: WebCalendar Exposed Installation'
cve: ''
severity: 高危
type: ''
vendor: k5n
product: WebCalendar
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/webcalendar-install.yaml
biupoc_url: https://poc.biu.life/ti/J75JduqR4fDBYWUtYoEFUvJ02GVMYtYctl9se3fJCyCrGfZK8gaggqjqzcaioBsHEUwXnWKLt1qD4YZtbAPf3wGIfQ
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/craigk5n/webcalendar
- https://www.icdsoft.com/en/kb/view/1602_installing_webcalendar_version_1_2_9
- https://www.k5n.us/webcalendar/webcalendar-support/
- https://www.exploit-db.com/exploits/40057
- https://www.bkpsl.org/calender/docs/WebCalendar-SysAdmin.html
- https://installatron.com/webcalendar/install
- https://github.com/craigk5n/webcalendar/blob/master/docs/installation.md
---

# webcalendar-install: WebCalendar Exposed Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/J75JduqR4fDBYWUtYoEFUvJ02GVMYtYctl9se3fJCyCrGfZK8gaggqjqzcaioBsHEUwXnWKLt1qD4YZtbAPf3wGIfQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：WebCalendar
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

WebCalendar is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: webcalendar-install

info:
  name: WebCalendar Exposed Installation
  author: ritikchaddha
  severity: high
  description: WebCalendar is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:k5n:webcalendar:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: k5n
    product: webcalendar
    shodan-query: title:"WebCalendar Setup Wizard"
    fofa-query: title="WebCalendar Setup Wizard"
  tags: misconfig,webcalendar,install,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/index.php"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>WebCalendar Setup Wizard'
          - '>WebCalendar Installation Wizard'
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100e3a7bb2c6fafc422e58167126a90a14ccb7ac5a6c62b629a2772ac978c58463e0220762b9389c0ded27c6c34d56606f552f63a777eb41980e835f301da6c4c747cab:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_webcalendar-install-webcalendar-exposed-installation.yaml`](../../pocs/2025/2025_webcalendar-install-webcalendar-exposed-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/webcalendar-install.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/craigk5n/webcalendar
- https://www.icdsoft.com/en/kb/view/1602_installing_webcalendar_version_1_2_9
- https://www.k5n.us/webcalendar/webcalendar-support/
- https://www.exploit-db.com/exploits/40057
- https://www.bkpsl.org/calender/docs/WebCalendar-SysAdmin.html
- https://installatron.com/webcalendar/install
- https://github.com/craigk5n/webcalendar/blob/master/docs/installation.md
