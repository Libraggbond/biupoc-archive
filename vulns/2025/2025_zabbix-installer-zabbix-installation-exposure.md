---
title: 'zabbix-installer: Zabbix Installation Exposure'
cve: ''
severity: 高危
type: ''
vendor: zabbix
product: zabbix
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/zabbix-installer.yaml
biupoc_url: https://poc.biu.life/ti/VNjzJl4fOoBmj4g4sakOWPahuceElKz1l5CU8bkZmaU5VvtpAM6XOZEDqeAuAgTKDouCbherlmaFwC1bcFA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/zabbix-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.5
- https://github.com/dhiyaneshdk
---

# zabbix-installer: Zabbix Installation Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VNjzJl4fOoBmj4g4sakOWPahuceElKz1l5CU8bkZmaU5VvtpAM6XOZEDqeAuAgTKDouCbherlmaFwC1bcFA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：zabbix
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Zabbix is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: zabbix-installer

info:
  name: Zabbix Installation Exposure
  author: DhiyaneshDK
  severity: high
  description: Zabbix is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query:
      - http.favicon.hash:892542951
      - http.title:"zabbix-server"
      - cpe:"cpe:2.3:a:zabbix:zabbix"
    product: zabbix
    vendor: zabbix
    fofa-query:
      - icon_hash=892542951
      - app="zabbix-监控系统" && body="saml"
      - title="zabbix-server"
    google-query: intitle:"zabbix-server"
  tags: misconfig,zabbix,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/setup.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>Installation</title>'
          - 'zabbix'
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100fb9e7c25330c1352576a933c8fd01856765f4a2d73292977821b20ff9d349be502202f4a415b7fc7664a09495100cee6aebf5cb50bce3bb9fa6a373268bccdae3f63:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_zabbix-installer-zabbix-installation-exposure.yaml`](../../pocs/2025/2025_zabbix-installer-zabbix-installation-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/zabbix-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.5
- https://github.com/dhiyaneshdk
