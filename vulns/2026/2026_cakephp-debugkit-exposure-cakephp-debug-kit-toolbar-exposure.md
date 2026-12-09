---
title: 'cakephp-debugkit-exposure: CakePHP - Debug Kit Toolbar Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: CakePHP
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cakephp-debugkit-exposure.yaml
biupoc_url: https://poc.biu.life/ti/qAiMaGmkeU6SwLKvnkhE_mrDZpLBPmXEbcsLYDZ9ZtRvu490BpFJ_7E6ERlWQEOaMIHKPFYaXcctmA9KscEFujYsq2CLGGxJJkmzDN1v
references:
- https://pentest-tools.com/vulnerabilities-exploits/cakephp-debug-kit-toolbar-exposure_28639
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cakephp-debugkit-exposure.yaml
- https://book.cakephp.org/debugkit/5/
- https://packagist.org/packages/cakephp/debug_kit
- https://cve.imfht.com/poc_detail/55bc006e026d4abcc1cd5da3a709eb4747d679a0
- https://discourse.cakephp.org/t/debug-kit-toolbar-and-authorisation/9890
---

# cakephp-debugkit-exposure: CakePHP - Debug Kit Toolbar Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qAiMaGmkeU6SwLKvnkhE_mrDZpLBPmXEbcsLYDZ9ZtRvu490BpFJ_7E6ERlWQEOaMIHKPFYaXcctmA9KscEFujYsq2CLGGxJJkmzDN1v) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：CakePHP
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected CakePHP Debug Kit toolbar, potentially leaking sensitive application information, database queries, and configuration.

## PoC

```yaml
id: cakephp-debugkit-exposure

info:
  name: CakePHP - Debug Kit Toolbar Exposure
  author: 0x_Akoko
  severity: medium
  description: |
    Detected CakePHP Debug Kit toolbar, potentially leaking sensitive application information, database queries, and configuration.
  reference:
    - https://github.com/cakephp/debug_kit
    - https://book.cakephp.org/debugkit/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 2
    shodan-query: http.html:"debug_kit"
    fofa-query: body="debug_kit" && body="CakePHP"
  tags: cakephp,debug,toolkit,exposure,php,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/debug-kit"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_any(body, "DebugKit Dashboard", "__debug_kit")'
        condition: and
# digest: 4a0a00473045022067d84f93b231cb2af6a496240a0b8983240815967c3f26e0975651376ee3a5da022100d12909fc0a6dc76da07468724d9f8920fa98fa1446ce0ecfa8d8e925e82a9748:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_cakephp-debugkit-exposure-cakephp-debug-kit-toolbar-exposure.yaml`](../../pocs/2026/2026_cakephp-debugkit-exposure-cakephp-debug-kit-toolbar-exposure.yaml)


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/cakephp-debug-kit-toolbar-exposure_28639
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cakephp-debugkit-exposure.yaml
- https://book.cakephp.org/debugkit/5/
- https://packagist.org/packages/cakephp/debug_kit
- https://cve.imfht.com/poc_detail/55bc006e026d4abcc1cd5da3a709eb4747d679a0
- https://discourse.cakephp.org/t/debug-kit-toolbar-and-authorisation/9890
