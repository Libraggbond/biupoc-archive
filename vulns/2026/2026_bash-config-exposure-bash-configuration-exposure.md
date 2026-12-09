---
title: 'bash-config-exposure: Bash Configuration - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: bash config exposure
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/bash-config-exposure.yaml
biupoc_url: https://poc.biu.life/ti/R5_HPosYGNc1ZAvdqHgCB75DwW6rcCu45PxVTiOYGgVpTt7-FlHQ2VpfdQO-dgD1Pj88WjnpuT_3q_MmL4UBd8o
references:
- https://pentest-tools.com/vulnerabilities-exploits/bash-configuration-exposure_28473
- https://s4e.io/tools/bash-configuration-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/pull/14615
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.7
- https://cve.imfht.com/poc_detail/cf7a34e2422ed488cb60a357fba38c897f5a6f9f
---

# bash-config-exposure: Bash Configuration - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/R5_HPosYGNc1ZAvdqHgCB75DwW6rcCu45PxVTiOYGgVpTt7-FlHQ2VpfdQO-dgD1Pj88WjnpuT_3q_MmL4UBd8o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：bash config exposure
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detected exposed bash configuration on web servers that could have contained sensitive information such as credentials, API keys, database connection strings, or internal paths.

## PoC

```yaml
id: bash-config-exposure

info:
  name: Bash Configuration - Exposure
  author: theamanrawat
  severity: low
  description: |
    Detected exposed bash configuration on web servers that could have contained sensitive information such as credentials, API keys, database connection strings, or internal paths.
  metadata:
    verified: true
  tags: exposure,config,misconfig,bash,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.bashrc"
      - "{{BaseURL}}/.bash_profile"
      - "{{BaseURL}}/.profile"
      - "{{BaseURL}}/.zshrc"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: regex
        part: body
        regex:
          - "usr/(local|bin)/"

      - type: word
        part: body
        words:
          - "export "
          - "source "
          - "if ["
          - "then"
          - "echo "
          - "for "
          - "do"
          - "done"
        condition: or

      - type: word
        part: body
        words:
          - "<html"
          - "<!DOCTYPE"
          - "404"
          - "Not Found"
        negative: true

      - type: status
        status:
          - 200
# digest: 4a0a00473045022003aa124c5d49a6a52760e2f602a2890e9f488401438042d82649ac47f62a3278022100821f75c64d3d4a90288fa19861b975e9bbc4487d4895e896898dc8bd6f525a2e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_bash-config-exposure-bash-configuration-exposure.yaml`](../../pocs/2026/2026_bash-config-exposure-bash-configuration-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/bash-config-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/bash-configuration-exposure_28473
- https://s4e.io/tools/bash-configuration-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/pull/14615
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.7
- https://cve.imfht.com/poc_detail/cf7a34e2422ed488cb60a357fba38c897f5a6f9f
