---
title: 'elfinder-version: elFinder 2.1.58 - Remote Code Execution'
cve: ''
severity: 高危
type: ''
vendor: ''
product: elFinder
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/elfinder-version.yaml
biupoc_url: https://poc.biu.life/ti/l7y2L6164HGvoHn1uXRD-RJ3C9dsKfr77vKCNroGEm8KmhrKTnnCysJTWrISDuk9akTj7Ac6ElVY6XktQvHtBzxwt-478oh488lnNvw
references:
- https://pentest-tools.com/vulnerabilities-exploits/elfinder-2158-remote-code-execution_1829
- https://nvd.nist.gov/vuln/detail/CVE-2021-32682
- https://github.com/Studio-42/elFinder/security/advisories/GHSA-wph3-44rj-92pr
- https://blog.sonarsource.com/elfinder-case-study-of-web-file-manager-vulnerabilities
- https://github.com/Studio-42/elFinder/issues/3295
- https://nvd.nist.gov/vuln/detail/CVE-2021-23394
- https://attackerkb.com/topics/llBeWZGXq9/cve-2021-32682
- https://github.com/Studio-42/elFinder/security/advisories/GHSA-qm58-cvvm-c5qr
- https://www.sentinelone.com/vulnerability-database/cve-2021-32682/
- https://security.snyk.io/vuln/SNYK-PHP-STUDIO42ELFINDER-1290554
---

# elfinder-version: elFinder 2.1.58 - Remote Code Execution

> 数据来源：[BiuPoC](https://poc.biu.life/ti/l7y2L6164HGvoHn1uXRD-RJ3C9dsKfr77vKCNroGEm8KmhrKTnnCysJTWrISDuk9akTj7Ac6ElVY6XktQvHtBzxwt-478oh488lnNvw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：elFinder
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

elFinder 2.1.58 is vulnerable to remote code execution. This can allow an attacker to execute arbitrary code and commands on the server hosting the elFinder PHP connector, even with minimal configuration.

## PoC

```yaml
id: elfinder-version

info:
  name: elFinder 2.1.58 - Remote Code Execution
  author: idealphase
  severity: critical
  description: elFinder 2.1.58 is vulnerable to remote code execution. This can allow an attacker to execute arbitrary code and commands on the server hosting the elFinder PHP connector, even with minimal configuration.
  remediation: The issues were patched in version 2.1.59. As a workaround, ensure the connector is not exposed without authentication.
  reference:
    - https://github.com/Studio-42/elFinder/
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H
    cvss-score: 10
    cwe-id: CWE-78
  metadata:
    max-request: 2
  tags: tech,elfinder,oss,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/js/elfinder.min.js"
      - "{{BaseURL}}/js/elFinder.version.js"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "elFinder - file manager for web"
          - "elFinder.prototype.version ="
        condition: or

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        group: 1
        regex:
          - '\* Version (.+) \('
          - "elFinder.prototype.version = '([0-9.]+)';"
# digest: 4b0a00483046022100c43eb224ad49f6a8516d0399576858fb7001c4a50e02b5f86138d6f09e05921d022100809f686639e2945afb9bfcb2ca6415b9e7db7a7e5ba37fd2dd4617b345ea30e3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_elfinder-version-elfinder-2-1-58-remote-code-execution.yaml`](../../pocs/2025/2025_elfinder-version-elfinder-2-1-58-remote-code-execution.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/elfinder-version.yaml
- https://pentest-tools.com/vulnerabilities-exploits/elfinder-2158-remote-code-execution_1829
- https://nvd.nist.gov/vuln/detail/CVE-2021-32682
- https://github.com/Studio-42/elFinder/security/advisories/GHSA-wph3-44rj-92pr
- https://blog.sonarsource.com/elfinder-case-study-of-web-file-manager-vulnerabilities
- https://github.com/Studio-42/elFinder/issues/3295
- https://nvd.nist.gov/vuln/detail/CVE-2021-23394
- https://attackerkb.com/topics/llBeWZGXq9/cve-2021-32682
- https://github.com/Studio-42/elFinder/security/advisories/GHSA-qm58-cvvm-c5qr
- https://www.sentinelone.com/vulnerability-database/cve-2021-32682/
- https://security.snyk.io/vuln/SNYK-PHP-STUDIO42ELFINDER-1290554
