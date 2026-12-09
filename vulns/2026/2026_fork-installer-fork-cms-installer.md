---
title: 'fork-installer: Fork CMS - Installer'
cve: ''
severity: 高危
type: ''
vendor: ''
product: fork CMS
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/fork-installer.yaml
biupoc_url: https://poc.biu.life/ti/rmEBmZVyW7b2zBM-FyHUsoonNzpBIlZfsAZmQ084Bgg0apVrlCKpFQYkt0mZEnnU66PVrw
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/installer/fork-installer.yaml
- https://docs.fork-cms.com/documentation/detail/installation/installation
- https://www.fork-cms.com/download
- https://github.com/forkcms/forkcms
- https://www.hawkhost.com/kb/web-hosting/softaculous/installing-fork-cms-with-softaculous/
- https://www.howtoforge.com/how-to-install-fork-cms-on-ubuntu-20-04/
- https://docs.fork-cms.com/documentation/detail/module-guide/creating-an-installer
- https://www.hongkiat.com/blog/fork-cms/
- https://www.fork-cms.com/
- https://github.com/projectdiscovery/nuclei-templates
---

# fork-installer: Fork CMS - Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rmEBmZVyW7b2zBM-FyHUsoonNzpBIlZfsAZmQ084Bgg0apVrlCKpFQYkt0mZEnnU66PVrw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：fork CMS
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

Fork CMS installer page was detected.

## PoC

```yaml
id: fork-installer

info:
  name: Fork CMS - Installer
  author: DhiyaneshDk
  severity: critical
  description: |
    Fork CMS installer page was detected.
  metadata:
    verified: true
    max-request: 1
    fofa-query: body="Install Fork CMS"
  tags: misconfig,exposure,fork,cms,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install/2'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Install Fork CMS"
          - "Settings"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502204ae7edea7f981d558c6419abe98b670d19df80e008188a08111ef0db3549cd0702210084aca7bb0a17ebb23970c5781355c5d64ec3485ef23641aaf2af998e2858f02c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_fork-installer-fork-cms-installer.yaml`](../../pocs/2026/2026_fork-installer-fork-cms-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/fork-installer.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/installer/fork-installer.yaml
- https://docs.fork-cms.com/documentation/detail/installation/installation
- https://www.fork-cms.com/download
- https://github.com/forkcms/forkcms
- https://www.hawkhost.com/kb/web-hosting/softaculous/installing-fork-cms-with-softaculous/
- https://www.howtoforge.com/how-to-install-fork-cms-on-ubuntu-20-04/
- https://docs.fork-cms.com/documentation/detail/module-guide/creating-an-installer
- https://www.hongkiat.com/blog/fork-cms/
- https://www.fork-cms.com/
- https://github.com/projectdiscovery/nuclei-templates
