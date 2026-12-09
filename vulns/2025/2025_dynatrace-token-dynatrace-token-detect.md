---
title: 'dynatrace-token: Dynatrace Token - Detect'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Dynatrace Token
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/dynatrace-token.yaml
biupoc_url: https://poc.biu.life/ti/UcyawozWIYYNHNDUnE_r6omGuYVOmoqrPzwne3FeuNa9m52bxF2Q7l_iUrn-koJjEoD4iQV99NQ
references:
- https://docs.dynatrace.com/docs/dynatrace-api/basics/dynatrace-api-authentication
- https://docs.dynatrace.com/docs/manage/identity-access-management/access-tokens-and-oauth-clients/access-tokens
- https://community.dynatrace.com/t5/Troubleshooting/How-to-Investigate-an-Exposed-Dynatrace-API-Token/ta-p/295528
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/dynatrace_token
- https://www.gitguardian.com/remediation/dynatrace-token
- https://registry.terraform.io/providers/dynatrace-oss/dynatrace/latest/docs/data-sources/api_token
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/secrets-policies/secrets-policy-index/git-secrets-39
---

# dynatrace-token: Dynatrace Token - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UcyawozWIYYNHNDUnE_r6omGuYVOmoqrPzwne3FeuNa9m52bxF2Q7l_iUrn-koJjEoD4iQV99NQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Dynatrace Token
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Dynatrace token was detected.

## PoC

```yaml
id: dynatrace-token

info:
  name: Dynatrace Token - Detect
  author: gaurang
  severity: high
  description: Dynatrace token was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
  tags: file,keys,token
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "dt0[a-zA-Z]{1}[0-9]{2}\\.[A-Z0-9]{24}\\.[A-Z0-9]{64}"

# Enhanced by md on 2023/05/04
# digest: 4a0a00473045022100b87dfc99077c8e62d0c2c8a1bbc302bd107f7cfb34da99eab61c97020e65431d022035c9062f41d470bbcdd1a46e5987edcdd6d93e9cac73493994f5715e944fb827:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dynatrace-token-dynatrace-token-detect.yaml`](../../pocs/2025/2025_dynatrace-token-dynatrace-token-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/dynatrace-token.yaml
- https://docs.dynatrace.com/docs/dynatrace-api/basics/dynatrace-api-authentication
- https://docs.dynatrace.com/docs/manage/identity-access-management/access-tokens-and-oauth-clients/access-tokens
- https://community.dynatrace.com/t5/Troubleshooting/How-to-Investigate-an-Exposed-Dynatrace-API-Token/ta-p/295528
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/dynatrace_token
- https://www.gitguardian.com/remediation/dynatrace-token
- https://registry.terraform.io/providers/dynatrace-oss/dynatrace/latest/docs/data-sources/api_token
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/secrets-policies/secrets-policy-index/git-secrets-39
