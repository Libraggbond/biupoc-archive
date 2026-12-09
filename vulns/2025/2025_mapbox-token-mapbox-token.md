---
title: 'mapbox-token: Mapbox Token'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Mapbox Token
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/mapbox-token.yaml
biupoc_url: https://poc.biu.life/ti/fYHSYHrhu9aqp0fOsD8ZNRyrTPSLaMCR2FYYvteG2c6mozVOznysJCQFH2c
references:
- https://docs.mapbox.com/api/accounts/tokens/
- https://docs.mapbox.com/help/dive-deeper/access-tokens/
- https://docs.mapbox.com/help/glossary/access-token/
- https://docs.mapbox.com/accounts/guides/tokens/
- https://www.mapbox.com/
- https://visgl.github.io/react-map-gl/docs/get-started/mapbox-tokens
- https://docs.mapbox.com/help/dive-deeper/how-to-use-mapbox-securely/
- https://stackoverflow.com/questions/54188530/mapbox-access-token-where-do-i-place-it
- https://wpmaps.com/help/create-a-mapbox-api-token-for-wp-maps/
- https://docs.redhuntlabs.com/docs/exposure-risks/credentials/mapbox_token
- https://github.com/mapbox/parse-mapbox-token
---

# mapbox-token: Mapbox Token

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fYHSYHrhu9aqp0fOsD8ZNRyrTPSLaMCR2FYYvteG2c6mozVOznysJCQFH2c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Mapbox Token
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: mapbox-token

info:
  name: Mapbox Token
  author: Devang-Solanki
  severity: medium
  reference:
    - https://docs.gitguardian.com/secrets-detection/detectors/specifics/mapbox_token
    - https://github.com/zricethezav/gitleaks/blob/master/cmd/generate/config/rules/mapbox.go
  metadata:
    verified: true
  tags: file,keys,token,mapbox
file:
  - extensions:
      - all

    extractors:
      - type: regex
        name: mapbox-public-token
        part: body
        regex:
          - 'pk\.eyJ1Ijoi\w+\.[\w-]*'

      - type: regex
        name: mapbox-secret-token
        part: body
        regex:
          - 'sk\.eyJ1Ijoi\w+\.[\w-]*'
# digest: 4a0a00473045022100879e0b18f15c9c84a441bffdeeb7a89bfcc2e0a5426c651b38a3f45313f9b49502201c74527d1b7416087a81cc3bbdb65bd7fcb2e31225b9a59434182fc71a0483fd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mapbox-token-mapbox-token.yaml`](../../pocs/2025/2025_mapbox-token-mapbox-token.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/mapbox-token.yaml
- https://docs.mapbox.com/api/accounts/tokens/
- https://docs.mapbox.com/help/dive-deeper/access-tokens/
- https://docs.mapbox.com/help/glossary/access-token/
- https://docs.mapbox.com/accounts/guides/tokens/
- https://www.mapbox.com/
- https://visgl.github.io/react-map-gl/docs/get-started/mapbox-tokens
- https://docs.mapbox.com/help/dive-deeper/how-to-use-mapbox-securely/
- https://stackoverflow.com/questions/54188530/mapbox-access-token-where-do-i-place-it
- https://wpmaps.com/help/create-a-mapbox-api-token-for-wp-maps/
- https://docs.redhuntlabs.com/docs/exposure-risks/credentials/mapbox_token
- https://github.com/mapbox/parse-mapbox-token
