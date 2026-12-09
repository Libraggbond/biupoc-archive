---
title: 'rubygems-api-key: RubyGems API Key'
cve: ''
severity: 高危
type: ''
vendor: rubygems
product: RubyGems API Key
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/ruby/rubygems-api-key.yaml
biupoc_url: https://poc.biu.life/ti/eV8mpXiOx_szbRVmNdGLIIVYwxlS8mHPNHGifpzczY8NihW-YhWRi6AwcqoKznVMsOTjgYUcqQ
references:
- https://guides.rubygems.org/api-key-scopes/
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/rubygems_apikey
- https://guides.rubygems.org/rubygems-org-api/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/secrets-policies/secrets-policy-index/git-secrets-64
- https://github.com/rubygems/rubygems.org/issues/2500
- https://guides.rubygems.org/rubygems-org-api-v2/
- https://github.com/rubygems/configure-rubygems-credentials
- http://claudijd.github.io/2015/02/06/stealing-rubygems-api-keys-during-post-exploitation/
- https://rubygems.org/profile/api_keys
---

# rubygems-api-key: RubyGems API Key

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eV8mpXiOx_szbRVmNdGLIIVYwxlS8mHPNHGifpzczY8NihW-YhWRi6AwcqoKznVMsOTjgYUcqQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：RubyGems API Key
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: rubygems-api-key

info:
  name: RubyGems API Key
  author: DhiyaneshDK
  severity: high
  reference:
    - https://github.com/praetorian-inc/noseyparker/blob/main/crates/noseyparker/data/default/builtin/rules/rubygems.yml
    - https://guides.rubygems.org/rubygems-org-api/
    - https://guides.rubygems.org/api-key-scopes/
  classification:
    cwe-id: CWE-522,CWE-540
    cpe: cpe:2.3:a:rubygems:rubygems:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: rubygems
    product: rubygems
  tags: rubygems,token,exposure,ruby,vuln,third-party

flow: http(1) && http(2)

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers:
      - type: regex
        part: body
        name: token
        regex:
          - "(rubygems_[a-f0-9]{48})"
        internal: true

  - raw:
      - |
        @Host: https://rubygems.org:443
        GET /api/v1/web_hooks.json HTTP/1.1
        Host: rubygems.org
        Authorization: {{token}}

    disable-path-automerge: true
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - '!contains(body, "Access Denied")'
          - 'contains(content_type, "application/json")'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - token
# digest: 4a0a00473045022100d806218249e6ee7f5d6165c3aee320ef005e0328ada7a625f7f8d9245befb7ac02206e0152e9ea05e0fbcf0ec09670af9b01ea391f4512f687d3b2eb79e5379a1423:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rubygems-api-key-rubygems-api-key.yaml`](../../pocs/2025/2025_rubygems-api-key-rubygems-api-key.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/ruby/rubygems-api-key.yaml
- https://guides.rubygems.org/api-key-scopes/
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/rubygems_apikey
- https://guides.rubygems.org/rubygems-org-api/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/secrets-policies/secrets-policy-index/git-secrets-64
- https://github.com/rubygems/rubygems.org/issues/2500
- https://guides.rubygems.org/rubygems-org-api-v2/
- https://github.com/rubygems/configure-rubygems-credentials
- http://claudijd.github.io/2015/02/06/stealing-rubygems-api-keys-during-post-exploitation/
- https://rubygems.org/profile/api_keys
