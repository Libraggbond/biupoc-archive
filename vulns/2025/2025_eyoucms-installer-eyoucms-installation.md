---
title: 'eyoucms-installer: EyouCMS - Installation'
cve: ''
severity: 高危
type: ''
vendor: eyoucms
product: eyoucms
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/eyoucms-installer.yaml
biupoc_url: https://poc.biu.life/ti/H9QVmldzA_Qggdinbpx8tZXDGWmCGBKNqPozTf55fDlMB357mL3M728HUQkmbv21BWXjphCXgkGNnPY
references:
- https://www.eyoucms.com/doc/operation/ruheanzhuang/583.html
- https://github.com/weng-xianhu/eyoucms
- https://www.eyoucms.com/zidian/28337.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.6
- https://www.bt.cn/bbs/thread-92297-1-1.html
- https://www.eyoucms.com/help/azwt/2022/0525/28420.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/eyoucms-installer.yaml
---

# eyoucms-installer: EyouCMS - Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H9QVmldzA_Qggdinbpx8tZXDGWmCGBKNqPozTf55fDlMB357mL3M728HUQkmbv21BWXjphCXgkGNnPY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：eyoucms
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

EyouCMS installation is exposed.

## PoC

```yaml
id: eyoucms-installer

info:
  name: EyouCMS - Installation
  author: ritikchaddha
  severity: high
  description: EyouCMS installation is exposed.
  metadata:
    verified: true
    max-request: 1
    fofa-query: title="eyoucms"
    product: eyoucms
    vendor: eyoucms
  tags: misconfig,eyoucms,install,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/index.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "EyouCms"
          - "/install/index.php?step=2"
          - "使用协议</p>"
        condition: and
        case-insensitive: true

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100b67402d130ea1ae9e0881af31bb54003f654965415cde53085fd363dfe7261af022100e665d09f93ec6bad4fca43a74f72bb8d86c6ae1094ebc5d55f643292624c4bfd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_eyoucms-installer-eyoucms-installation.yaml`](../../pocs/2025/2025_eyoucms-installer-eyoucms-installation.yaml)


## 参考链接

- https://www.eyoucms.com/doc/operation/ruheanzhuang/583.html
- https://github.com/weng-xianhu/eyoucms
- https://www.eyoucms.com/zidian/28337.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.6
- https://www.bt.cn/bbs/thread-92297-1-1.html
- https://www.eyoucms.com/help/azwt/2022/0525/28420.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/eyoucms-installer.yaml
