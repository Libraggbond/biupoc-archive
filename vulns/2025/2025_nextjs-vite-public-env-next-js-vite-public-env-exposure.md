---
title: 'nextjs-vite-public-env: Next.js / Vite Public ENV Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Next.js
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/nextjs-vite-public-env.yaml
biupoc_url: https://poc.biu.life/ti/Z9UnhRU5Tip_FoyL0dcU35OXFySSECmnx-j7bPGILcEazwuoJvJPMW-k4HrmLV72Ge-ABu6VjNzoiRX_MNqcsTH0kcBZJ-FeWQLopg
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.1
- https://cve.imfht.com/poc_detail/da38afe25678a3a270f1670a384781162017c9ac
- https://nextjs.org/docs/pages/guides/environment-variables
- https://vite.dev/guide/env-and-mode
- https://github.com/projectdiscovery/nuclei-templates
---

# nextjs-vite-public-env: Next.js / Vite Public ENV Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Z9UnhRU5Tip_FoyL0dcU35OXFySSECmnx-j7bPGILcEazwuoJvJPMW-k4HrmLV72Ge-ABu6VjNzoiRX_MNqcsTH0kcBZJ-FeWQLopg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Next.js
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Identified public environment variables exposed to the client in Next.js (__NEXT_DATA__.env) and Vite applications through runtime configurations.Extended to detect any exposed Supabase URL on the page, regardless of variable name.

## PoC

```yaml
id: nextjs-vite-public-env

info:
  name: Next.js / Vite Public ENV Exposure
  author: Hamza Sahin,incogbyte
  severity: medium
  description: |
    Identified public environment variables exposed to the client in Next.js (__NEXT_DATA__.env) and Vite applications through runtime configurations.
    Extended to detect any exposed Supabase URL on the page, regardless of variable name.
  reference:
    - https://nextjs.org/docs/app/building-your-application/configuring/environment-variables
    - https://vite.dev/guide/env-and-mode.html
    - https://supabase.com/docs/guides/api#api-keys
  metadata:
    verified: true
  tags: exposure,env,nextjs,vite,supabase,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: regex
        part: body
        regex:
          - '(?i)"NEXT_PUBLIC_SUPABASE_URL"\s*:\s*"https?://[a-z0-9\.\-:/]+"'
          - '(?i)"NEXT_PUBLIC_SUPABASE_ANON_KEY"\s*:\s*"[A-Za-z0-9\.\-_]{20,}"'
          - '(?i)\bVITE_SUPABASE_URL\b"\s*:\s*"https?://[a-z0-9\.\-:/]+"'
          - '(?i)\bVITE_SUPABASE_ANON_KEY\b"\s*:\s*"[A-Za-z0-9\.\-_]{20,}"'
          - '(?i)window\.__env\s*=\s*\{[^}]*?(SUPABASE_(URL|ANON_KEY))[^}]*?\}'
          - '(?i)__NEXT_DATA__.*?"env"\s*:\s*\{[^}]*?NEXT_PUBLIC_[A-Z0-9_]{2,}'
          - '(?i)\bVITE_[A-Z0-9_]{2,}"\s*:\s*"[^"]{3,}'
        condition: or

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        part: body
        name: supabase_url
        group: 1
        regex:
          - '(?i)"NEXT_PUBLIC_SUPABASE_URL"\s*:\s*"(https?://[a-z0-9\.\-:/]+)"'
          - '(?i)\bVITE_SUPABASE_URL\b"\s*:\s*"(https?://[a-z0-9\.\-:/]+)"'

      - type: regex
        part: body
        name: supabase_anon_key
        group: 1
        regex:
          - '(?i)"NEXT_PUBLIC_SUPABASE_ANON_KEY"\s*:\s*"([A-Za-z0-9\.\-_]{20,})"'
          - '(?i)\bVITE_SUPABASE_ANON_KEY\b"\s*:\s*"([A-Za-z0-9\.\-_]{20,})"'

      - type: regex
        part: body
        name: public_env
        regex:
          - '(?i)"(NEXT_PUBLIC_[A-Z0-9_]{2,})"\s*:\s*"([^"]{3,})"'
          - '(?i)"(VITE_[A-Z0-9_]{2,})"\s*:\s*"([^"]{3,})"'
# digest: 4a0a004730450220384e4ace3a3e442ae6eec9014c77523cc929ca0f34161d32115ffc21f860081d022100fdb8290e4f2f1624155f59401f3e0852634c2106915f421e3e592e6be9968b6a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_nextjs-vite-public-env-next-js-vite-public-env-exposure.yaml`](../../pocs/2025/2025_nextjs-vite-public-env-next-js-vite-public-env-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/nextjs-vite-public-env.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.1
- https://cve.imfht.com/poc_detail/da38afe25678a3a270f1670a384781162017c9ac
- https://nextjs.org/docs/pages/guides/environment-variables
- https://vite.dev/guide/env-and-mode
- https://github.com/projectdiscovery/nuclei-templates
