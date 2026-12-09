---
title: 'lazy-file-manager: Lazy File Manager'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Lazy File Manager
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/lazy-file.yaml
biupoc_url: https://poc.biu.life/ti/PROC9O0jOYakg63RvxsHw4X5Phj4P282DM1D3n9bhn60i6MVUQ0AMSuzJ40MyZynRCZSGpM
references:
- https://s4e.io/tools/lazy-file-manager-exposure-scanner
- https://github.com/hannob/snallygaster/blob/main/TESTS.md
- https://gitlab.com/gitlab-org/security-products/dast/-/blob/main/CHANGELOG.md
- https://www.darknet.org.uk/2018/04/snallygaster-scan-for-secret-files-on-http-servers/
---

# lazy-file-manager: Lazy File Manager

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PROC9O0jOYakg63RvxsHw4X5Phj4P282DM1D3n9bhn60i6MVUQ0AMSuzJ40MyZynRCZSGpM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Lazy File Manager
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

lfm.php file in exposed in Lazy File Manager.

## PoC

```yaml
id: lazy-file-manager

info:
  name: Lazy File Manager
  author: amsda
  severity: medium
  description: lfm.php file in exposed in Lazy File Manager.
  metadata:
    max-request: 1
  tags: exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/lfm.php"

    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200

      - type: word
        words:
          - Lazy File Manager
# digest: 490a0046304402206ad9c2105689713bac3bf22c7925f17edff6f738ee6c9529570665650b6b3868022027abf9f29d4aef9af338d52cd1bdc8ffd20709c3f81bb0dd9124edfccd77f893:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_lazy-file-manager-lazy-file-manager.yaml`](../../pocs/2025/2025_lazy-file-manager-lazy-file-manager.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/lazy-file.yaml
- https://s4e.io/tools/lazy-file-manager-exposure-scanner
- https://github.com/hannob/snallygaster/blob/main/TESTS.md
- https://gitlab.com/gitlab-org/security-products/dast/-/blob/main/CHANGELOG.md
- https://www.darknet.org.uk/2018/04/snallygaster-scan-for-secret-files-on-http-servers/
