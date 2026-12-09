---
title: 'akeeba-installer: Akeeba Backup Installer - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: akeeba
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/akeeba-installer.yaml
biupoc_url: https://poc.biu.life/ti/0ahKZAkYkcRIfBgD89db7x_kYg0UjNklAWGb2ajrufa0JDlcGGgcJ7XUs1AVHjfbA6bXsQH2FL4wGLlLlfNsFdoh
references:
- https://www.scribd.com/document/750003702/nykaa
- https://cxsecurity.com/issue/WLB-2019010194
- https://www.akeeba.com/products/akeeba-backup.html
- https://www.akeeba.com/documentation/akeeba-backup-documentation/backup-now.html
- https://extensions.joomla.org/extension/akeeba-backup/
- https://www.acunetix.com/vulnerabilities/web/akeeba-backup-access-control-bypass/
- https://blog.sucuri.net/2014/10/the-details-behind-the-akeeba-backup-vulnerability.html
- https://www.securityweek.com/access-control-bypass-flaw-patched-akeeba-backup-joomla/
---

# akeeba-installer: Akeeba Backup Installer - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0ahKZAkYkcRIfBgD89db7x_kYg0UjNklAWGb2ajrufa0JDlcGGgcJ7XUs1AVHjfbA6bXsQH2FL4wGLlLlfNsFdoh) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：akeeba
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Akeeba Backup is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: akeeba-installer

info:
  name: Akeeba Backup Installer - Exposure
  author: DhiyaneshDK
  severity: high
  description: Akeeba Backup is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Akeeba Backup"
  tags: misconfig,akeeba,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/installation/index.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Akeeba Backup Installer'

      - type: status
        status:
          - 200
# digest: 490a0046304402204b761c758bbd3c7d9c9a2b4b4c2de81eac8bded21d9c7d321ea89ac5bdb68f2302203ef6ea42a2295adcf1780f75634d7926c881d82d8766905d0524cb3a8c21649b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_akeeba-installer-akeeba-backup-installer-exposure.yaml`](../../pocs/2025/2025_akeeba-installer-akeeba-backup-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/akeeba-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://cxsecurity.com/issue/WLB-2019010194
- https://www.akeeba.com/products/akeeba-backup.html
- https://www.akeeba.com/documentation/akeeba-backup-documentation/backup-now.html
- https://extensions.joomla.org/extension/akeeba-backup/
- https://www.acunetix.com/vulnerabilities/web/akeeba-backup-access-control-bypass/
- https://blog.sucuri.net/2014/10/the-details-behind-the-akeeba-backup-vulnerability.html
- https://www.securityweek.com/access-control-bypass-flaw-patched-akeeba-backup-joomla/
