---
title: 'sftp-deployment-config: Atom SFTP Configuration File - Detect'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Atom
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/sftp-deployment-config.yaml
biupoc_url: https://poc.biu.life/ti/TR1L8GjBe0Sme7-8w-DcWK_aFzq7CrO7G21YR7Bw54jLJImfOuNEcpo4yZNK4WDYkktLNXnesCz-fhi003L8OY2aQhwG-0nhDHXt56qgw1Ro0A
references:
- https://github.com/ping-0day/templates/blob/main/sftp-deployment-config.yaml
- https://s4e.io/tools/atom-sftp-exposure-scanner
- https://www.scribd.com/document/750003702/nykaa
---

# sftp-deployment-config: Atom SFTP Configuration File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TR1L8GjBe0Sme7-8w-DcWK_aFzq7CrO7G21YR7Bw54jLJImfOuNEcpo4yZNK4WDYkktLNXnesCz-fhi003L8OY2aQhwG-0nhDHXt56qgw1Ro0A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Atom
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Atom SFTP deployment configuration file was detected. File contains server details and credentials.

## PoC

```yaml
id: sftp-deployment-config

info:
  name: Atom SFTP Configuration File - Detect
  author: geeknik
  severity: high
  description: |
    Atom SFTP deployment configuration file was detected. File contains server details and credentials.
  reference:
    - https://atom.io/packages/sftp-deployment
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    github-query: filename:deployment-config.json sftp
  tags: sftp,atom,config,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/deployment-config.json"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"host":'
          - '"username":'
          - '"password":'
          - '"remotePath":'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022035051e86c5fb186a1b9179e14917ac7f4b8990956094aa1f7562d8e52275349e02203adbac0f232aa96e851064e63d0ef00f96dec82e29d802bee96b4fd24fb8549a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sftp-deployment-config-atom-sftp-configuration-file-detect.yaml`](../../pocs/2025/2025_sftp-deployment-config-atom-sftp-configuration-file-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/sftp-deployment-config.yaml
- https://github.com/ping-0day/templates/blob/main/sftp-deployment-config.yaml
- https://s4e.io/tools/atom-sftp-exposure-scanner
- https://www.scribd.com/document/750003702/nykaa
