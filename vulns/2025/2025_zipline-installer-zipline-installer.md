---
title: 'zipline-installer: Zipline - Installer'
cve: ''
severity: 高危
type: ''
vendor: ''
product: zipline-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/zipline-installer.yaml
biupoc_url: https://poc.biu.life/ti/XvhCICFB1dCpkny6Wh8aEO0aDwD8bF5uRJDJ9gat4aidRa4Z44Wg9oNUOQvVT_gCZpKK
references:
- https://github.com/diced/zipline
- https://zipline.diced.sh
- https://github.com/diced/zipline/discussions/433
- https://github.com/cssnr/zipline-android
- https://github.com/community-scripts/ProxmoxVE/issues/3966
- https://github.com/quantopian/zipline
- https://zipline.ml4trading.io/install
- https://github.com/stefan-jansen/zipline-reloaded
---

# zipline-installer: Zipline - Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XvhCICFB1dCpkny6Wh8aEO0aDwD8bF5uRJDJ9gat4aidRa4Z44Wg9oNUOQvVT_gCZpKK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：zipline-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Zipline installer setup was detected.

## PoC

```yaml
id: zipline-installer

info:
  name: Zipline - Installer
  author: pussycat0x
  severity: critical
  description: |
    Zipline installer setup was detected.
  reference:
    - https://zipline.diced.sh/docs/get-started/docker
  metadata:
    verified: true
    max-request: 1
  tags: misconfig,setup,zipline,installer,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/setup"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Setup Zipline"
          - "Configuration"
          - "Create a super-admin account"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022053246739a997d4e3f583fb4e65821dbebf46feab459a0ef2a959afaca4ecb0600221008e3d31ba7d90c71e46bb2784e1d2fb09c227d3d80818dc0d6ddf8240fb549ca0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_zipline-installer-zipline-installer.yaml`](../../pocs/2025/2025_zipline-installer-zipline-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/zipline-installer.yaml
- https://github.com/diced/zipline
- https://zipline.diced.sh
- https://github.com/diced/zipline/discussions/433
- https://github.com/cssnr/zipline-android
- https://github.com/community-scripts/ProxmoxVE/issues/3966
- https://github.com/quantopian/zipline
- https://zipline.ml4trading.io/install
- https://github.com/stefan-jansen/zipline-reloaded
