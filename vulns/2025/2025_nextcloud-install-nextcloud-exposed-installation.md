---
title: 'nextcloud-install: Nextcloud Exposed Installation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: nextcloud install
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/nextcloud-install.yaml
biupoc_url: https://poc.biu.life/ti/peXPcnpgGSFsvnEIX-om2xU4nU4WLoZE6zsF_SmwNnb2W4n8lPuiQklbu2XWBYd0-7Bz7myjd1nWhUtUEa8
references:
- https://www.scribd.com/document/750003702/nykaa
- https://nextcloud.com/install/
- https://docs.nextcloud.com/server/stable/admin_manual/installation/index.html
- https://docs.nextcloud.com/server/stable/admin_manual/installation/source_installation.html
- https://github.com/nextcloud/all-in-one
- https://www.reddit.com/r/NextCloud/comments/1iky3a9/basic_nextcloud_install_instructions_for_newbie/
- https://help.nextcloud.com/t/how-to-properly-install-and-harden-nextcloud-for-rocksolid-and-secure-work-on-a-proxmox-physical-machine/182262
---

# nextcloud-install: Nextcloud Exposed Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/peXPcnpgGSFsvnEIX-om2xU4nU4WLoZE6zsF_SmwNnb2W4n8lPuiQklbu2XWBYd0-7Bz7myjd1nWhUtUEa8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：nextcloud install
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Nextcloud installation is exposed.

## PoC

```yaml
id: nextcloud-install

info:
  name: Nextcloud Exposed Installation
  author: skeltavik
  severity: high
  description: Nextcloud installation is exposed.
  reference:
    - https://docs.nextcloud.com/server/latest/admin_manual/installation/installation_wizard.html
  metadata:
    max-request: 1
  tags: tech,nextcloud,storage,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<fieldset id="adminaccount"><legend>Create an <strong>admin account</strong></legend>'
          - '<legend><a id="showAdvanced" tabindex="0" href="#">Storage &amp; database'
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100bc7c88dece3827baeecad89b88d5dfc33b1c717587819c23e6d196fc9bd8e114022100e90813165f2f0ff5821c1cc30a0382e00dee27f50e165fb93c778b4b2512b7cc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_nextcloud-install-nextcloud-exposed-installation.yaml`](../../pocs/2025/2025_nextcloud-install-nextcloud-exposed-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/nextcloud-install.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://nextcloud.com/install/
- https://docs.nextcloud.com/server/stable/admin_manual/installation/index.html
- https://docs.nextcloud.com/server/stable/admin_manual/installation/source_installation.html
- https://github.com/nextcloud/all-in-one
- https://www.reddit.com/r/NextCloud/comments/1iky3a9/basic_nextcloud_install_instructions_for_newbie/
- https://help.nextcloud.com/t/how-to-properly-install-and-harden-nextcloud-for-rocksolid-and-secure-work-on-a-proxmox-physical-machine/182262
