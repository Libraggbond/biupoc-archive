---
title: 'exposed-vscode: Visual Studio Code Directories - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Visual Studio Code
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/exposed-vscode.yaml
biupoc_url: https://poc.biu.life/ti/piR4difE3Gsx_rIh-9qZCRMO-XFW4syJzj_Pe6Z962w4rPum2psfvLidXgwJeGgLEs1uG9GjHghQhnshz4LZ4jlXqfDfhLBUKaJNFQ
references:
- https://github.com/projectdiscovery/nuclei-templates/issues/1557
- https://s4e.io/tools/visual-studio-code-directories-exposure-scanner
- https://blog.theredguild.org/detecting-malicious-vscode-extensions-an-exploration/
- https://arxiv.org/html/2412.00707v1
- https://github.com/projectdiscovery/nuclei-templates
---

# exposed-vscode: Visual Studio Code Directories - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/piR4difE3Gsx_rIh-9qZCRMO-XFW4syJzj_Pe6Z962w4rPum2psfvLidXgwJeGgLEs1uG9GjHghQhnshz4LZ4jlXqfDfhLBUKaJNFQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Visual Studio Code
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Visual Studio Code directories were detected.

## PoC

```yaml
id: exposed-vscode

info:
  name: Visual Studio Code Directories - Detect
  author: aashiq
  severity: medium
  description: Visual Studio Code directories were detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: vscode,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.vscode/"

    matchers:
      - type: word
        words:
          - "Index of /.vscode"
        part: body
# digest: 4a0a00473045022100b463e67ceb5ddeb047cb32d93f8ab2ae4ef36dbcd3a72631350e2686d5ed46a1022054212e6e1243b0081a60f218ec6a8e64fe9234efaeec567de664c06d1440a10d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_exposed-vscode-visual-studio-code-directories-detect.yaml`](../../pocs/2025/2025_exposed-vscode-visual-studio-code-directories-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/exposed-vscode.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/1557
- https://s4e.io/tools/visual-studio-code-directories-exposure-scanner
- https://blog.theredguild.org/detecting-malicious-vscode-extensions-an-exploration/
- https://arxiv.org/html/2412.00707v1
- https://github.com/projectdiscovery/nuclei-templates
