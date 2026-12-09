---
title: 'fortra-filecatalyst-anonymous-access: Fortra FileCatalyst - Anonymous Access'
cve: ''
severity: 低危
type: ''
vendor: fortra
product: Fortra FileCatalyst
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/fortra-filecatalyst-anonymous-access.yaml
biupoc_url: https://poc.biu.life/ti/qVieBL6KYXCmQMHZlBz6OH-pzruW63gvWVwOMZB5BgIBUfX_NWEES_O1v_nOkpoPl6TrTYfBJLqR--i5Q9lAqKXyrmHClBfBcerNTJNjGYKF6w
references:
- https://pentest-tools.com/vulnerabilities-exploits/fortra-filecatalyst-anonymous-access_28637
- https://www.tenable.com/security/research/tra-2024-25
- https://www.threatdown.com/blog/upgrade-now-critical-fortra-filecatalyst-workflow-vulnerability-needs-your-attention/
- https://www.scworld.com/news/fortra-filecatalyst-rce-bug-disclosed-full-poc-exploit-available
- https://www.goanywhere.com/products/filecatalyst/filecatalyst-workflow
- https://www.fortra.com/security/advisories/product-security/fi-2024-003
- https://support.fortra.com/filecatalyst/kb-articles/filecatalyst-workflow-release-notes-NGZkZGYwZTYtYzVlOC1lYzExLWJiM2MtMDAwZDNhMzNjOTdi
- https://github.com/projectdiscovery/nuclei-templates
- https://www.bleepingcomputer.com/news/security/fortra-fixes-critical-filecatalyst-workflow-hardcoded-password-issue/
- https://thehackernews.com/2024/03/fortra-patches-critical-rce.html
---

# fortra-filecatalyst-anonymous-access: Fortra FileCatalyst - Anonymous Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qVieBL6KYXCmQMHZlBz6OH-pzruW63gvWVwOMZB5BgIBUfX_NWEES_O1v_nOkpoPl6TrTYfBJLqR--i5Q9lAqKXyrmHClBfBcerNTJNjGYKF6w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Fortra FileCatalyst
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detects Fortra FileCatalyst web interfaces that allow anonymous or guest access. FileCatalyst is a managed file transfer solution, and anonymous access to its portal can expose sensitive files and configuration if not properly secured. This template checks for publicly accessible instances with guest or unauthenticated user functionality.

## PoC

```yaml
id: fortra-filecatalyst-anonymous-access

info:
  name: Fortra FileCatalyst - Anonymous Access
  author: ritikchaddha
  severity: low
  description: |
    Detects Fortra FileCatalyst web interfaces that allow anonymous or guest access. FileCatalyst is a managed file transfer solution, and anonymous access to its portal can expose sensitive files and configuration if not properly secured. This template checks for publicly accessible instances with guest or unauthenticated user functionality.
  reference:
    - https://www.fortra.com/products/filecatalyst
    - https://www.fortra.com/products/filecatalyst/resources/security-best-practices
  metadata:
    verified: true
    max-request: 1
    vendor: fortra
    product: filecatalyst
    shodan-query: title:"FileCatalyst"
    fofa-query: title="FileCatalyst"
  tags: filecatalyst,fortra,anonymous,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/workflow/jsp/downloadFiles.jsp"

    redirects: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '</i>Guest'
          - 'Logout</a>'
          - 'FileCatalyst'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402201e8bc98bc46481157b6dffa0062c971312abe33cbd003b44d0e74ac60598601402205a298f371c9e6dc0353303acfeb4ef57ed5720294fa275ad296079fc7fed597e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_fortra-filecatalyst-anonymous-access-fortra-filecatalyst-anonymous-access.yaml`](../../pocs/2026/2026_fortra-filecatalyst-anonymous-access-fortra-filecatalyst-anonymous-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/fortra-filecatalyst-anonymous-access.yaml
- https://pentest-tools.com/vulnerabilities-exploits/fortra-filecatalyst-anonymous-access_28637
- https://www.tenable.com/security/research/tra-2024-25
- https://www.threatdown.com/blog/upgrade-now-critical-fortra-filecatalyst-workflow-vulnerability-needs-your-attention/
- https://www.scworld.com/news/fortra-filecatalyst-rce-bug-disclosed-full-poc-exploit-available
- https://www.goanywhere.com/products/filecatalyst/filecatalyst-workflow
- https://www.fortra.com/security/advisories/product-security/fi-2024-003
- https://support.fortra.com/filecatalyst/kb-articles/filecatalyst-workflow-release-notes-NGZkZGYwZTYtYzVlOC1lYzExLWJiM2MtMDAwZDNhMzNjOTdi
- https://github.com/projectdiscovery/nuclei-templates
- https://www.bleepingcomputer.com/news/security/fortra-fixes-critical-filecatalyst-workflow-hardcoded-password-issue/
- https://thehackernews.com/2024/03/fortra-patches-critical-rce.html
