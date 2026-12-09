---
title: 'turbo-website-installer: Turbo Website Reviewer Installer Panel'
cve: ''
severity: 高危
type: ''
vendor: ''
product: turbo-website-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/turbo-website-installer.yaml
biupoc_url: https://poc.biu.life/ti/FgiVxwNeqvaz0x6FTj7D9NzLTdeq64HvHFnuLp3dmp7E-DQ-mealNK97dn74qALlYKIf5grnAmXugWlv3L1jdxzn_aczdpxT_NA
references:
- https://s4e.io/tools/turbo-website-reviewer-web-installer-scanner
- https://www.youtube.com/watch?v=0Nqkiw1pAaQ
- https://www.turboseotools.com/website-reviewer
- https://gplplugins.club/product/turbo-website-reviewer-in-depth-seo-analysis-tool/
- https://turbo-website-review.en.softonic.com/chrome/extension
- https://vuinsider.com/resources/turbo-website-reviewer-in-depth-seo-analysis-tool.389/
- https://www.nullsto.com/resources/turbo-website-reviewer-in-depth-seo-analysis-tool.1759/
- https://www.youtube.com/watch?v=AX3fLOT8xH4
- https://xenvn.com/threads/turbo-website-reviewer-in-depth-seo-analysis-tool.550/
- https://www.inkthemes.com/market/seo-analysis-script/
- https://nullphpscript.com/post/turbo-website-reviewer-in-depth-seo-analysis-tool-nulled/
- https://prothemes.biz/index.php?route=product/product&product_id=91
- https://pulsar.hostcarry.net/
---

# turbo-website-installer: Turbo Website Reviewer Installer Panel

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FgiVxwNeqvaz0x6FTj7D9NzLTdeq64HvHFnuLp3dmp7E-DQ-mealNK97dn74qALlYKIf5grnAmXugWlv3L1jdxzn_aczdpxT_NA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：turbo-website-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Turbo Website Reviewer is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: turbo-website-installer

info:
  name: Turbo Website Reviewer Installer Panel
  author: tess
  severity: high
  description: Turbo Website Reviewer is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Turbo Website Reviewer"
  tags: turbo,misconfig,exposure,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/admin/install/install.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Turbo Website Reviewer | Installer panel"
          - ">Admin!</a> </p>"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100cb6e353e51df1a83db4d3b417d8e534b9be4d8b105500e585907a21302930040022012a99b24eecb90d1afb5c4f857779b3c9dd8717cf1c546aa81c9104d803980d5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_turbo-website-installer-turbo-website-reviewer-installer-panel.yaml`](../../pocs/2025/2025_turbo-website-installer-turbo-website-reviewer-installer-panel.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/turbo-website-installer.yaml
- https://s4e.io/tools/turbo-website-reviewer-web-installer-scanner
- https://www.youtube.com/watch?v=0Nqkiw1pAaQ
- https://www.turboseotools.com/website-reviewer
- https://gplplugins.club/product/turbo-website-reviewer-in-depth-seo-analysis-tool/
- https://turbo-website-review.en.softonic.com/chrome/extension
- https://vuinsider.com/resources/turbo-website-reviewer-in-depth-seo-analysis-tool.389/
- https://www.nullsto.com/resources/turbo-website-reviewer-in-depth-seo-analysis-tool.1759/
- https://www.youtube.com/watch?v=AX3fLOT8xH4
- https://xenvn.com/threads/turbo-website-reviewer-in-depth-seo-analysis-tool.550/
- https://www.inkthemes.com/market/seo-analysis-script/
- https://nullphpscript.com/post/turbo-website-reviewer-in-depth-seo-analysis-tool-nulled/
- https://prothemes.biz/index.php?route=product/product&product_id=91
- https://pulsar.hostcarry.net/
