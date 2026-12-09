---
title: 'sphinxsearch-config: Sphinx Search Config - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: sphinxsearch-config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/sphinxsearch-config.yaml
biupoc_url: https://poc.biu.life/ti/1UOECLFyKu07AzUPpLt_DFWsdW-achvJSLMgI7xXBTrqt_FY3Jek_5IWlHNoLkdJeqgdkIYnELZFcuK48GKdTMIM
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://sphinxsearch.com/docs/latest/confgroup-index.html
- https://www.ivinco.com/blog/five-ways-to-configure-sphinx-search-engine
- https://mariadb.com/docs/server/server-usage/storage-engines/sphinx-storage-engine/configuring-sphinx
- https://sphinxsearch.com/docs/current.html
- https://www.phpbb.com/community/viewtopic.php?t=2640991
---

# sphinxsearch-config: Sphinx Search Config - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1UOECLFyKu07AzUPpLt_DFWsdW-achvJSLMgI7xXBTrqt_FY3Jek_5IWlHNoLkdJeqgdkIYnELZFcuK48GKdTMIM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：sphinxsearch-config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

sphinx.conf file contains SQL credentials and is publicly accessible.

## PoC

```yaml
id: sphinxsearch-config

info:
  name: Sphinx Search Config - Exposure
  author: gtrrnr
  severity: high
  description: sphinx.conf file contains SQL credentials and is publicly accessible.
  impact: |
    An attacker can use leaked credentials to gain access to database.
  reference:
    - https://github.com/manticorp/SphinxSearch/blob/master/sphinx.conf.example
  metadata:
    verified: true
    max-request: 7
  tags: sphinx,sphinxsearch,exposure,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/config/development.sphinx.conf"
      - "{{BaseURL}}/config/production.sphinx.conf"
      - "{{BaseURL}}/configs/sphinx.conf"
      - "{{BaseURL}}/search/configs/sphinx.conf"
      - "{{BaseURL}}/sphinx.conf"
      - "{{BaseURL}}/sphinx/sphinx.conf"
      - "{{BaseURL}}/sphinxsearch/sphinx.conf"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "sql_user"
          - "sql_pass"
          - "indexer"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022049ab1652f5acfe50b74bfa7e5dd5745681fd39ce4c2482b743dbe6e7f3f98523022100a8433ec7f79fc13fa7815654cafd91ecd83a23154c34f488716be4ae347889d4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sphinxsearch-config-sphinx-search-config-exposure.yaml`](../../pocs/2025/2025_sphinxsearch-config-sphinx-search-config-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/sphinxsearch-config.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://sphinxsearch.com/docs/latest/confgroup-index.html
- https://www.ivinco.com/blog/five-ways-to-configure-sphinx-search-engine
- https://mariadb.com/docs/server/server-usage/storage-engines/sphinx-storage-engine/configuring-sphinx
- https://sphinxsearch.com/docs/current.html
- https://www.phpbb.com/community/viewtopic.php?t=2640991
