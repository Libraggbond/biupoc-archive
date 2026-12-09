---
title: 'filestash-admin-config: Filestash Admin Password Configuration'
cve: ''
severity: 高危
type: ''
vendor: filestash
product: Filestash Admin
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/filestash-admin-config.yaml
biupoc_url: https://poc.biu.life/ti/8VQcwR6pjb6nA4IBvbTjbLf01dl_LYeLfJfC1r4T_UeX6W_bzaj7pFRTN58CJ7MoBWn9ijfkbSvywkm3pGbFR7OdrGcmAm3p_tw
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.1
- https://github.com/mickael-kerjean/filestash/issues/162
- https://github.com/mickael-kerjean/filestash/issues/816
- https://www.filestash.app/docs/install-and-upgrade/
- https://www.filestash.app/docs/guide/configuration.html
- https://helgeklein.com/blog/samba-smb-web-access-through-filestash-with-passthrough-auth/
- https://xxlsteve.net/blog/how-to-install-filestash/
- https://github.com/mickael-kerjean/filestash/issues/745
- https://docs.klutch.sh/guides/open-source-software/filestash/
---

# filestash-admin-config: Filestash Admin Password Configuration

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8VQcwR6pjb6nA4IBvbTjbLf01dl_LYeLfJfC1r4T_UeX6W_bzaj7pFRTN58CJ7MoBWn9ijfkbSvywkm3pGbFR7OdrGcmAm3p_tw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Filestash Admin
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Filestash is susceptible to the Admin Password Configuration page exposure due to misconfiguration.

## PoC

```yaml
id: filestash-admin-config

info:
  name: Filestash Admin Password Configuration
  author: DhiyaneshDK
  severity: high
  description: |
    Filestash is susceptible to the Admin Password Configuration page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:filestash:filestash:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: filestash
    product: filestash
    shodan-query: html:"<title>Admin Console</title>"
  tags: exposure,filestash,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/admin/setup"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>Admin Console</title>'
          - 'component-loader'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022073ecf02a598e51735df29bcbc13676c4b03ed5e083c88c34d7259e4750660c2d022058fbfecc645f417e59cc58a3b99f5d5e1ab331dd217aa207bc7555f49a29870a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_filestash-admin-config-filestash-admin-password-configuration.yaml`](../../pocs/2025/2025_filestash-admin-config-filestash-admin-password-configuration.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/filestash-admin-config.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.1
- https://github.com/mickael-kerjean/filestash/issues/162
- https://github.com/mickael-kerjean/filestash/issues/816
- https://www.filestash.app/docs/install-and-upgrade/
- https://www.filestash.app/docs/guide/configuration.html
- https://helgeklein.com/blog/samba-smb-web-access-through-filestash-with-passthrough-auth/
- https://xxlsteve.net/blog/how-to-install-filestash/
- https://github.com/mickael-kerjean/filestash/issues/745
- https://docs.klutch.sh/guides/open-source-software/filestash/
