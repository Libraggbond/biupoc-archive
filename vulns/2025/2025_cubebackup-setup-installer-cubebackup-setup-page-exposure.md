---
title: 'cubebackup-setup-installer: CubeBackup Setup Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: cubebackupsinstaller
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/cubebackup-setup-installer.yaml
biupoc_url: https://poc.biu.life/ti/-ThNFF5cJqI_VqGUYi6ZKJxzqR8GK8Q3szRsaDMkD_tou5obmAlamqUQPSUxlzv6RfrqUGcVOgHjZcgltKSMTiK_ctUyI6JMb8iuAA
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://s4e.io/tools/cubebackup-setup-page-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://www.cubebackup.com/docs/user_guide/installation/
- https://www.cubebackup.com/docs/user_guide/initial_config_windows/
---

# cubebackup-setup-installer: CubeBackup Setup Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-ThNFF5cJqI_VqGUYi6ZKJxzqR8GK8Q3szRsaDMkD_tou5obmAlamqUQPSUxlzv6RfrqUGcVOgHjZcgltKSMTiK_ctUyI6JMb8iuAA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：cubebackupsinstaller
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed CubeBackup Setup page.

## PoC

```yaml
id: cubebackup-setup-installer

info:
  name: CubeBackup Setup Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed CubeBackup Setup page.
  reference:
    - https://www.cubebackup.com/
  metadata:
    verified: true
    max-request: 1
    fofa-query: body="CubeBackup setup"
  tags: misconfig,install,exposure,cubebackup,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "CubeBackup setup"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100d20b54fb17e4903def998d60d19af429e92acc3d28b79b533e47d15901fd54730220434312bf4d5bc19f979c6c4c0ba8c0907c3d7d6f0aa1c1223e6af25656002fde:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cubebackup-setup-installer-cubebackup-setup-page-exposure.yaml`](../../pocs/2025/2025_cubebackup-setup-installer-cubebackup-setup-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/cubebackup-setup-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://s4e.io/tools/cubebackup-setup-page-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://www.cubebackup.com/docs/user_guide/installation/
- https://www.cubebackup.com/docs/user_guide/initial_config_windows/
