---
title: 'supabase-studio-exposure: Supabase Studio - Exposure'
cve: ''
severity: 高危
type: ''
vendor: supabase
product: Supabase Studio
published: '2026-05-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/supabase-studio-exposure.yaml
biupoc_url: https://poc.biu.life/ti/4ZryMZ-fxnsndHd1IzUu-CnPF9_G3whZo3uDR1ryentYHmSJx9Xr0eJuaI_sT5PUO9Wkj90UJCkmloj-5v8
references:
- https://pentest-tools.com/vulnerabilities-exploits/supabase-studio-exposure_29268
- https://s4e.io/tools/supabase-studio-exposure-1359
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/supabase-studio-panel.yaml
- https://github.com/bscript/supabase-exposure-check
- https://supabase.com/docs/guides/self-hosting/docker
- https://supabase.com/docs/guides/self-hosting#securing-your-services
- https://projectdiscovery.io/nuclei
- https://supabase.com/blog/supabase-studio
---

# supabase-studio-exposure: Supabase Studio - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4ZryMZ-fxnsndHd1IzUu-CnPF9_G3whZo3uDR1ryentYHmSJx9Xr0eJuaI_sT5PUO9Wkj90UJCkmloj-5v8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Supabase Studio
- **收录日期**：2026-05-09
- **PoC 状态**：Public

## 描述

Supabase Studio (the official self-hosted Supabase admin dashboard) was detected exposed without authentication.

## PoC

```yaml
id: supabase-studio-exposure

info:
  name: Supabase Studio - Exposure
  author: theamanrawat
  severity: high
  description: |
    Supabase Studio (the official self-hosted Supabase admin dashboard) was detected exposed without authentication.
  reference:
    - https://supabase.com/docs/guides/self-hosting/docker
    - https://supabase.com/docs/guides/self-hosting#securing-your-services
  metadata:
    verified: true
    max-request: 2
    vendor: supabase
    product: supabase-studio
    shodan-query: http.html:"Supabase Studio"
    fofa-query: body="Supabase Studio"
  tags: misconfig,supabase,supabase-studio,exposure,panel,unauth

http:
  - method: GET
    path:
      - "{{BaseURL}}/project/default"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "text/html")'
          - 'contains_all(body, "<title>Supabase", "Supabase Studio")'
        condition: and

  - method: GET
    path:
      - "{{BaseURL}}/api/platform/profile"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "application/json")'
          - 'contains_all(body, "primary_email", "organizations", "projects")'
        condition: and
# digest: 490a004630440220293bed90efadbf65074b2b588d2fbd620e6f4cfbc62e58fb4825e26018921b3602201493397c070bbf7fe0c7e5687c67181a34e8a19885e9e48be86b80ea3748ad5c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_supabase-studio-exposure-supabase-studio-exposure.yaml`](../../pocs/2026/2026_supabase-studio-exposure-supabase-studio-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/supabase-studio-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/supabase-studio-exposure_29268
- https://s4e.io/tools/supabase-studio-exposure-1359
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/supabase-studio-panel.yaml
- https://github.com/bscript/supabase-exposure-check
- https://supabase.com/docs/guides/self-hosting/docker
- https://supabase.com/docs/guides/self-hosting#securing-your-services
- https://projectdiscovery.io/nuclei
- https://supabase.com/blog/supabase-studio
