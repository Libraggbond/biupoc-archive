---
title: 'trilium-notes-installer: Trilium Notes Installer - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Trilium Notes Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/trilium-notes-installer.yaml
biupoc_url: https://poc.biu.life/ti/aKW26Z5ThIg0Z1nIul-8WXooTMntg0FUZo5rJH2xBz4RdBOnUmvJoOB82GZvV5TcBVqpRJhe27_iITgJHb7XP6HXlzEU8w
references:
- https://github.com/projectdiscovery/nuclei-templates
- https://mygit.osfipin.com/release/157148884
- https://www.scribd.com/document/750003702/nykaa
- https://triliumnotes.org/
- https://github.com/TriliumNext/trilium
---

# trilium-notes-installer: Trilium Notes Installer - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aKW26Z5ThIg0Z1nIul-8WXooTMntg0FUZo5rJH2xBz4RdBOnUmvJoOB82GZvV5TcBVqpRJhe27_iITgJHb7XP6HXlzEU8w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Trilium Notes Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects if the Trilium Notes setup page is accessible.

## PoC

```yaml
id: trilium-notes-installer

info:
  name: Trilium Notes Installer - Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    Detects if the Trilium Notes setup page is accessible.
  metadata:
    max-request: 1
    shodan-query: "html:\"Trilium Notes\""
  tags: trilium,setup,misconfig,installer,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/setup"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Trilium Notes setup"

      - type: status
        status:
          - 200
# digest: 490a0046304402203e4be880545e1e92b83a107c7aadcf57b997380e57417c1d45ae4da8d298d5f302202fa788a5a711d15c54090896fc847b412e5d6dddfdcd18de4dab95c3c612f1e0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_trilium-notes-installer-trilium-notes-installer-exposure.yaml`](../../pocs/2025/2025_trilium-notes-installer-trilium-notes-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/trilium-notes-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://mygit.osfipin.com/release/157148884
- https://www.scribd.com/document/750003702/nykaa
- https://triliumnotes.org/
- https://github.com/TriliumNext/trilium
