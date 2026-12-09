---
title: 'rexify-config-exposure: Rexify Configuration - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Rexify
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/rexify-config-exposure.yaml
biupoc_url: https://poc.biu.life/ti/jWzWMzkBz0RQGDdBNxj5b217HzI4Y4rooQRZ5JYRMoVBOJo351Fec5CHmjAkaOEclLgBvhxeTKNW0_KKkkqc6lOjcg
references:
- https://s4e.io/tools/rexify-configuration-exposure-detection-scanner
- https://pentest-tools.com/vulnerabilities-exploits/rexify-configuration-exposure_28398
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://github.com/projectdiscovery/nuclei-templates
- https://cve.imfht.com/poc_detail/d5507f058f69664b70fbf1836f89605f62cabd5a
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.6
---

# rexify-config-exposure: Rexify Configuration - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jWzWMzkBz0RQGDdBNxj5b217HzI4Y4rooQRZ5JYRMoVBOJo351Fec5CHmjAkaOEclLgBvhxeTKNW0_KKkkqc6lOjcg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Rexify
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Rexfile configuration from the Rex/Rexify automation framework was exposed. These files may contain SSH credentials, server hostnames, private key paths, and other sensitive data.

## PoC

```yaml
id: rexify-config-exposure

info:
  name: Rexify Configuration - Exposure
  author: theamanrawat
  severity: high
  description: |
    Rexfile configuration from the Rex/Rexify automation framework was exposed. These files may contain SSH credentials, server hostnames, private key paths, and other sensitive data.
  reference:
    - https://www.rexify.org/
  metadata:
    verified: true
    max-request: 1
  tags: exposure,config,rexify,rex,devops,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/Rexfile"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "use Rex"
          - "task"
          - "group"
          - "user"
          - "password"
          - "desc"
        condition: and
        part: body

      - type: status
        status:
          - 200
# digest: 4a0a0047304502207abc1571f0db5dd2b18a3a3a3f8b1e2dfb7d47ece9914b79eb168a4e8af097cc022100f6b8e430c78e5c3236bef51cb9530f6d73b981e9bdfcc317b7ae36ebd2d82cda:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_rexify-config-exposure-rexify-configuration-exposure.yaml`](../../pocs/2026/2026_rexify-config-exposure-rexify-configuration-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/rexify-config-exposure.yaml
- https://s4e.io/tools/rexify-configuration-exposure-detection-scanner
- https://pentest-tools.com/vulnerabilities-exploits/rexify-configuration-exposure_28398
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://github.com/projectdiscovery/nuclei-templates
- https://cve.imfht.com/poc_detail/d5507f058f69664b70fbf1836f89605f62cabd5a
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.6
