---
title: 'iis-directory-browsing: IIS Directory Browsing Detection'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: IIS Directory Browsing
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/iis/iis-directory-browsing.yaml
biupoc_url: https://poc.biu.life/ti/2V4q2oQBeVYXZJmYOTg5N3Z-NwHSkDXBLXMdf50Z9sonnNCdW9ho1SA33kmOiZ9XCdtDnxRBuura0luHNhiLhb8t7w
references:
- https://learn.microsoft.com/en-us/iis/configuration/system.webserver/directorybrowse
- https://calcomsoftware.com/directory-browsing-iis-keep-it-behind-closed-doors/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://nuclei-templates.com/vulnerability/dast/
- https://stackoverflow.com/questions/39707868/how-to-determine-if-directory-browsing-is-turned-on-in-iis-in-the-site-app-and
- https://sambabox.io/docs/en/domain-management/migrate-existing/enabling-directory-browsing-iis.html
- https://www.tenable.com/audits/items/CIS_MS_IIS_10_v1.2.1_Level_1.audit:bb4bd5ef188c52a0b5db12d7d940c900
- https://www.rewriteguide.com/iis-enable-disable-directory-browsing/
- https://techexpert.tips/iis/iis-disable-directory-browsing/
- https://learn.microsoft.com/en-us/previous-versions/iis/settings-schema/ms691327(v=vs.90)
---

# iis-directory-browsing: IIS Directory Browsing Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2V4q2oQBeVYXZJmYOTg5N3Z-NwHSkDXBLXMdf50Z9sonnNCdW9ho1SA33kmOiZ9XCdtDnxRBuura0luHNhiLhb8t7w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：IIS Directory Browsing
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensures IIS directory browsing is disabled to prevent exposure of file structures.

## PoC

```yaml
id: iis-directory-browsing

info:
  name: IIS Directory Browsing Detection
  author: pussycat0x
  severity: high
  description: |
    Ensures IIS directory browsing is disabled to prevent exposure of file structures.
  reference:
    - https://wiki.devsecopsguides.com/docs/checklists/iis/
  tags: iis,windows,file,hardening

file:
  - extensions:
      - all

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<system.webServer>"

      - type: word
        words:
          - '<directoryBrowse enabled="true" />'
        negative: true
# digest: 4a0a00473045022100a9b78b8fd2902c89717d71b1455d7965921aeab7d00a24cdd93186e592af46ca02203d974f7dac2a56eb58d1f2d31c059d5ad2149f911f98811dcb2507092b05b420:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_iis-directory-browsing-iis-directory-browsing-detection.yaml`](../../pocs/2025/2025_iis-directory-browsing-iis-directory-browsing-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/iis/iis-directory-browsing.yaml
- https://learn.microsoft.com/en-us/iis/configuration/system.webserver/directorybrowse
- https://calcomsoftware.com/directory-browsing-iis-keep-it-behind-closed-doors/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://nuclei-templates.com/vulnerability/dast/
- https://stackoverflow.com/questions/39707868/how-to-determine-if-directory-browsing-is-turned-on-in-iis-in-the-site-app-and
- https://sambabox.io/docs/en/domain-management/migrate-existing/enabling-directory-browsing-iis.html
- https://www.tenable.com/audits/items/CIS_MS_IIS_10_v1.2.1_Level_1.audit:bb4bd5ef188c52a0b5db12d7d940c900
- https://www.rewriteguide.com/iis-enable-disable-directory-browsing/
- https://techexpert.tips/iis/iis-disable-directory-browsing/
- https://learn.microsoft.com/en-us/previous-versions/iis/settings-schema/ms691327(v=vs.90)
