---
title: 'krayin-installer: Krayin CMS - Installer'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Krayin CMS
published: '2026-05-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/krayin-installer.yaml
biupoc_url: https://poc.biu.life/ti/rDTgzqIsTorN3FqqIOGSHpArbcrbKMgXOYSZ7u_TK5MxijLx55atKWD4QOaXddDF1hV-1HmC
references:
- https://devdocs.krayincrm.com/2.2/introduction/installation.html
- https://krayincrm.com/download/
- https://github.com/krayin/laravel-crm
- https://devdocs.krayincrm.com/1.x/introduction/installation.html
- https://krayincrm.com/
- https://packagist.org/packages/krayin/laravel-crm
- https://pentest-tools.com/vulnerabilities-exploits/krayin-cms-installer_29216
- https://devdocs.krayincrm.com/2.0/introduction/installation.html
- https://docs.focusnic.com/en/tutorial/almalinux/8/web-server/apache/apps/krayincrm
- https://cloudkul.com/blog/how-to-install-krayin-on-ubuntu-20-04/
---

# krayin-installer: Krayin CMS - Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rDTgzqIsTorN3FqqIOGSHpArbcrbKMgXOYSZ7u_TK5MxijLx55atKWD4QOaXddDF1hV-1HmC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Krayin CMS
- **收录日期**：2026-05-09
- **PoC 状态**：Public

## 描述

Krayin CRM installer page was detected.

## PoC

```yaml
id: krayin-installer

info:
  name: Krayin CMS - Installer
  author: theamanrawat
  severity: high
  description: |
    Krayin CRM installer page was detected.
  metadata:
    verified: true
    max-request: 1
    fofa-query: body="Krayin Installer"
  tags: misconfig,exposure,krayin,crm,install

http:
  - method: GET
    path:
      - '{{BaseURL}}/install'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Krayin Installer"
          - "Welcome to Installation"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100e92248d7e57c9581f26ae72c97012d1fc44e4d656ee368fca219fa776eb9892e02206efca973945f45ce0a752b25896d764d9c71e39e5cb2eddfc7a0256b71546c8a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_krayin-installer-krayin-cms-installer.yaml`](../../pocs/2026/2026_krayin-installer-krayin-cms-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/krayin-installer.yaml
- https://devdocs.krayincrm.com/2.2/introduction/installation.html
- https://krayincrm.com/download/
- https://github.com/krayin/laravel-crm
- https://devdocs.krayincrm.com/1.x/introduction/installation.html
- https://krayincrm.com/
- https://packagist.org/packages/krayin/laravel-crm
- https://pentest-tools.com/vulnerabilities-exploits/krayin-cms-installer_29216
- https://devdocs.krayincrm.com/2.0/introduction/installation.html
- https://docs.focusnic.com/en/tutorial/almalinux/8/web-server/apache/apps/krayincrm
- https://cloudkul.com/blog/how-to-install-krayin-on-ubuntu-20-04/
