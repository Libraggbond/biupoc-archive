---
title: 'dot-credentials-exposure: Dot Credentials - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Dot Credentials
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/dot-credentials-exposure.yaml
biupoc_url: https://poc.biu.life/ti/5_Fis9_G-sdfVH7csYhvSCcM2dVv0nMpyLW5bpIvrnvShL4Arp4Hxr1bM56YaX_fzSQIf9Y8SNC7u1Lgq5o
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/dot-credentials-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/dot-credentials-exposure_28650
- https://s4e.io/tools/dot-credentials-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/issues/14922
- https://github.com/projectdiscovery/nuclei-templates/releases
---

# dot-credentials-exposure: Dot Credentials - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5_Fis9_G-sdfVH7csYhvSCcM2dVv0nMpyLW5bpIvrnvShL4Arp4Hxr1bM56YaX_fzSQIf9Y8SNC7u1Lgq5o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Dot Credentials
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected the presence of a .credentials file and extracts sensitive authentication tokens, passwords, or API keys.

## PoC

```yaml
id: dot-credentials-exposure

info:
  name: Dot Credentials - Exposure
  author: theamanrawat
  severity: high
  description: |
    Detected the presence of a .credentials file and extracts sensitive authentication tokens, passwords, or API keys.
  metadata:
    verified: true
    max-request: 1
  tags: exposure,config,credentials,sensitive,token,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.credentials"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "client_id"
          - "client_secret"
          - "access_token"
          - "refresh_token"
          - "password"
          - "aws_access_key_id"
        condition: or

      - type: word
        part: body
        words:
          - "<html"
          - "<body"
          - "<!DOCTYPE"
          - "<script"
          - "<?php"
        negative: true

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        part: body
        name: aws_access_key
        group: 1
        regex:
          - "(?i)aws_access_key_id\\s*[:=]\\s*[\"']?([A-Z0-9]{20})[\"']?"

      - type: regex
        part: body
        name: aws_secret_key
        group: 1
        regex:
          - "(?i)aws_secret_access_key\\s*[:=]\\s*[\"']?([A-Za-z0-9/+=]{40})[\"']?"

      - type: regex
        part: body
        name: generic_secrets
        group: 1
        regex:
          - "(?i)(?:client_secret|access_token|refresh_token|password|secret)\\s*[:=]\\s*[\"']?([a-zA-Z0-9_\\-\\.~]+)[\"']?"

      - type: regex
        part: body
        name: client_id
        group: 1
        regex:
          - "(?i)client_id\\s*[:=]\\s*[\"']?([a-zA-Z0-9_\\-\\.]+)[\"']?"
# digest: 4b0a00483046022100bdaaa15d055535f3fc1acea9dae21832bde882364d498eb58fd1941bd030e5eb022100b8723465a4b97b4bb9726c07ecf308ea2ae94ed78b0ee8f327691c8bbeb9e10a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_dot-credentials-exposure-dot-credentials-exposure.yaml`](../../pocs/2026/2026_dot-credentials-exposure-dot-credentials-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/dot-credentials-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/dot-credentials-exposure_28650
- https://s4e.io/tools/dot-credentials-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/issues/14922
- https://github.com/projectdiscovery/nuclei-templates/releases
