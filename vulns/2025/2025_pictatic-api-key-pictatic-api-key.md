---
title: 'pictatic-api-key: Pictatic API Key'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Pictatic
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/pictatic-api-key.yaml
biupoc_url: https://poc.biu.life/ti/TkSlIOIvez_WN6G8m7EPkLh6iHINFhJynbA9TZaAdXqjl_-FqSdqSUiRyaZ27VX_J4Yw948
references:
- https://semgrep.dev/playground/r/generic.secrets.security.detected-picatic-api-key.detected-picatic-api-key
- https://raw.githubusercontent.com/mazen160/secrets-patterns-db/master/datasets/nuclei-regexes.yml
- https://github.com/rohitcoder/hawk-eye/blob/main/fingerprint.yml
- https://documentation.commvault.com/v11/commcell-console/personally_identifiable_information_pii_entity_types.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.3.5
- https://github.com/dxa4481/truffleHogRegexes/blob/master/truffleHogRegexes/regexes.json
- https://medium.com/@MohammedDavoodi/security-for-bitbucket-server-d7c2eae87905
---

# pictatic-api-key: Pictatic API Key

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TkSlIOIvez_WN6G8m7EPkLh6iHINFhJynbA9TZaAdXqjl_-FqSdqSUiRyaZ27VX_J4Yw948) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Pictatic
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: pictatic-api-key

info:
  name: Pictatic API Key
  author: gaurang
  severity: high
  tags: keys,file,token
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "sk_live_[0-9a-z]{32}"
# digest: 490a00463044022028b492d8b67abcf33b6a7a2ce8f28928e093518009b327fd651c96edbcdee022022017a0d7280afde91033e78ff3e2159662f1f1c8fb28af1adfe71d7be2e16e7f57:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_pictatic-api-key-pictatic-api-key.yaml`](../../pocs/2025/2025_pictatic-api-key-pictatic-api-key.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/pictatic-api-key.yaml
- https://semgrep.dev/playground/r/generic.secrets.security.detected-picatic-api-key.detected-picatic-api-key
- https://raw.githubusercontent.com/mazen160/secrets-patterns-db/master/datasets/nuclei-regexes.yml
- https://github.com/rohitcoder/hawk-eye/blob/main/fingerprint.yml
- https://documentation.commvault.com/v11/commcell-console/personally_identifiable_information_pii_entity_types.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.3.5
- https://github.com/dxa4481/truffleHogRegexes/blob/master/truffleHogRegexes/regexes.json
- https://medium.com/@MohammedDavoodi/security-for-bitbucket-server-d7c2eae87905
