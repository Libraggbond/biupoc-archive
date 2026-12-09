---
title: 'basercms-install: baserCMS Installation - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: baserCMS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/basercms-install.yaml
biupoc_url: https://poc.biu.life/ti/kkNXaqoV9tbq6XWSCCWphcWR3iAZoCVpJEZbfCFo0yy12uYRCWILDkq42k9a6wdRDcoqYwLG9Wqr3ATAckJyLCxJGA
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
- https://pentest-tools.com/vulnerabilities-exploits/basercms-installation-exposure_26930
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/ritikchaddha
- https://baserproject.github.io/5/introduce/
- https://advisories.gitlab.com/pkg/composer/baserproject/basercms/
- https://github.com/baserproject/basercms
---

# basercms-install: baserCMS Installation - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kkNXaqoV9tbq6XWSCCWphcWR3iAZoCVpJEZbfCFo0yy12uYRCWILDkq42k9a6wdRDcoqYwLG9Wqr3ATAckJyLCxJGA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：baserCMS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

baserCMS installation panel was detected. This indicates an incomplete installation that could be exploited by unauthorized users to set up the CMS with attacker-controlled parameters.

## PoC

```yaml
id: basercms-install

info:
  name: baserCMS Installation - Exposure
  author: ritikchaddha
  severity: critical
  description: |
    baserCMS installation panel was detected. This indicates an incomplete installation that could be exploited by unauthorized users to set up the CMS with attacker-controlled parameters.
  remediation: |
    Complete the installation process immediately or restrict access to the installation page.
  reference:
    - https://basercms.net/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:H/A:H
    cvss-score: 9.4
    cwe-id: CWE-284
  metadata:
    max-request: 1
    verified: true
    product: baserCMS
    shodan-query: http.favicon.hash:-236105569
    fofa-query: app="baserCMS"
  tags: misconfig,install,basercms,cms,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "basercms"
          - "<form action=\"/installations/step"
        condition: and
        case-insensitive: true

      - type: status
        status:
          - 200
# digest: 4a0a0047304502207a30a31ce17e80b95e75d5377ef98a93e06a15183ec932e1c647d5301285d4f2022100f8a885ab238856b5af0276fb8783f8ad41fdff1d6eb5a65944ac9fd7a4943c4f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_basercms-install-basercms-installation-exposure.yaml`](../../pocs/2025/2025_basercms-install-basercms-installation-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/basercms-install.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
- https://pentest-tools.com/vulnerabilities-exploits/basercms-installation-exposure_26930
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/ritikchaddha
- https://baserproject.github.io/5/introduce/
- https://advisories.gitlab.com/pkg/composer/baserproject/basercms/
- https://github.com/baserproject/basercms
