---
title: 'gitea-installer: Gitea Installer Exposure'
cve: ''
severity: 中危
type: ''
vendor: gitea
product: Gitea Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/gitea-installer.yaml
biupoc_url: https://poc.biu.life/ti/5w87_CKYsBX0w3qI72Wd-v6ATqJQmM5Dbz_CzP-DyJXI96DmbokSp1ZrGLokIid_aSIAFyCEgnk
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.gitea.com/installation/install-from-binary
- https://github.com/uvulpos/gitea-installer
- https://github.com/lanbugs/gitea_installer
- https://git.coolaj86.com/coolaj86/gitea-installer.sh
- https://forum.gitea.com/t/unattended-gitea-installation-from-the-cli/3373
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.4.1
---

# gitea-installer: Gitea Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5w87_CKYsBX0w3qI72Wd-v6ATqJQmM5Dbz_CzP-DyJXI96DmbokSp1ZrGLokIid_aSIAFyCEgnk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Gitea Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Gitea is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: gitea-installer

info:
  name: Gitea Installer Exposure
  author: DhiyaneshDk
  severity: medium
  description: Gitea is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:gitea:gitea:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: gitea
    product: gitea
    shodan-query: 'title:"Installation -  Gitea: Git with a cup of tea"'
  tags: misconfig,gitea,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Installation -  Gitea: Git with a cup of tea'
          - 'Database Name'
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502202a9a5a82da7299a704b2476c1c725a2d442848e9133323094f4372d4d1541d3d022100c69d9dd2b608c351e181f0835cb88f2c6e93e3554e7297ba4ebead0f7a22925f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gitea-installer-gitea-installer-exposure.yaml`](../../pocs/2025/2025_gitea-installer-gitea-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/gitea-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.gitea.com/installation/install-from-binary
- https://github.com/uvulpos/gitea-installer
- https://github.com/lanbugs/gitea_installer
- https://git.coolaj86.com/coolaj86/gitea-installer.sh
- https://forum.gitea.com/t/unattended-gitea-installation-from-the-cli/3373
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.4.1
