---
title: 'typo3-debug-mode: TYPO3 Debug Mode Enabled'
cve: ''
severity: 低危
type: ''
vendor: typo3
product: typo3 debug mode
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/typo3-debug-mode.yaml
biupoc_url: https://poc.biu.life/ti/B51rfbepPxpDb7RqbAESEu3z5CnFhSj2JHzPXAzjlULmB4N_k9FaX_WK3DCKRx6LZCzV5gT-t8hZ9jA8p4E
references:
- https://www.acunetix.com/vulnerabilities/web/typo3-debug-mode-enabled/
- https://synacktiv.com/en/publications/typo3-leak-to-remote-code-execution
- https://s4e.io/tools/typo3-debug-mode-debug-page-scanner
- https://docs.typo3.org/m/typo3/reference-coreapi/main/en-us/ApiOverview/Debugging/Index.html
- https://docs.typo3.org/p/netzmacher/launch/main/en-us/Help/Errorhandling/Enabling/Index.html
- https://docs.typo3.org/m/typo3/guide-contributionworkflow/main/en-us/DebuggingTypo3/Index.html
---

# typo3-debug-mode: TYPO3 Debug Mode Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B51rfbepPxpDb7RqbAESEu3z5CnFhSj2JHzPXAzjlULmB4N_k9FaX_WK3DCKRx6LZCzV5gT-t8hZ9jA8p4E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：typo3 debug mode
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

TYPO3 Debug Mode is enabled.

## PoC

```yaml
id: typo3-debug-mode

info:
  name: TYPO3 Debug Mode Enabled
  author: tess,FLX
  severity: low
  description: TYPO3 Debug Mode is enabled.
  classification:
    cpe: cpe:2.3:a:typo3:typo3:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: typo3
    product: typo3
    shodan-query: http.title:"TYPO3 Exception"
  tags: typo3,debug,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "TYPO3 Exception"
          - "Uncaught TYPO3 Exception"
        condition: or

      - type: dsl
        dsl:
          - "status_code >= 500 && status_code < 600"
# digest: 490a0046304402203e3077bd94ee7a4c34163337b68626e50527c37a3d2fe23b818e6f67c4ecc80f02205a46288417c249dfc3f1c8c1f5a580f1c1fa0ab9d07cf6f4c0ab25796707ab1d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_typo3-debug-mode-typo3-debug-mode-enabled.yaml`](../../pocs/2025/2025_typo3-debug-mode-typo3-debug-mode-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/typo3-debug-mode.yaml
- https://www.acunetix.com/vulnerabilities/web/typo3-debug-mode-enabled/
- https://synacktiv.com/en/publications/typo3-leak-to-remote-code-execution
- https://s4e.io/tools/typo3-debug-mode-debug-page-scanner
- https://docs.typo3.org/m/typo3/reference-coreapi/main/en-us/ApiOverview/Debugging/Index.html
- https://docs.typo3.org/p/netzmacher/launch/main/en-us/Help/Errorhandling/Enabling/Index.html
- https://docs.typo3.org/m/typo3/guide-contributionworkflow/main/en-us/DebuggingTypo3/Index.html
