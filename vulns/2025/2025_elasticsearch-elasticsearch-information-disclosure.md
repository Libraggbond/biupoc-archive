---
title: 'elasticsearch: ElasticSearch Information Disclosure'
cve: ''
severity: 低危
type: ''
vendor: elasticsearch
product: elasticsearch ElasticSearch
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/elasticsearch.yaml
biupoc_url: https://poc.biu.life/ti/Nwf3LcdYaTP9QOrV61JjER_e1CGftURAYlO5RjzBrdHW8rjKSMAzpZvIA-SClvlMCl4nynld-2ILIvBxbSrElGum-A
references:
- https://www.sentinelone.com/vulnerability-database/cve-2020-7021/
- https://discuss.elastic.co/t/elastic-search-unrestricted-information-disclosure-vulnerability-version-7-16-2/377920
- https://www.tenable.com/plugins/nessus/101025
- https://nvd.nist.gov/vuln/detail/cve-2018-3831
- https://discuss.elastic.co/t/elasticsearch-8-18-8-8-19-5-9-0-8-9-1-5-security-update-esa-2025-18/382453
- https://github.com/advisories/GHSA-62ww-4p3p-7fhj
- https://www.sentinelone.com/vulnerability-database/cve-2021-22132/
- https://access.redhat.com/security/cve/CVE-2020-7021
- https://discuss.elastic.co/t/elastic-stack-7-11-0-and-6-8-14-security-update/263915
- https://nvd.nist.gov/vuln/detail/cve-2021-22146
- https://www.rapid7.com/db/modules/auxiliary/scanner/http/elasticsearch_memory_disclosure/
- https://www.exploit-db.com/exploits/50149
---

# elasticsearch: ElasticSearch Information Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Nwf3LcdYaTP9QOrV61JjER_e1CGftURAYlO5RjzBrdHW8rjKSMAzpZvIA-SClvlMCl4nynld-2ILIvBxbSrElGum-A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：elasticsearch ElasticSearch
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Internal information is exposed in elasticsearch to external users.

## PoC

```yaml
id: elasticsearch

info:
  name: ElasticSearch Information Disclosure
  author: Shine,c-sh0,geeknik
  severity: low
  description: Internal information is exposed in elasticsearch to external users.
  classification:
    cpe: cpe:2.3:a:elasticsearch:elasticsearch:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 4
    vendor: elasticsearch
    product: elasticsearch
    shodan-query: "ElasticSearch"
  tags: elastic,unauth,elasticsearch,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/?pretty'
      - '{{BaseURL}}/_cat/indices?v'
      - '{{BaseURL}}/_all/_search'
      - "{{BaseURL}}/_cluster/health?pretty"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"took":'
          - '"number" :'
          - '"number_of_nodes"'
        condition: or

      - type: word
        part: header
        words:
          - application/json
          - application/vnd.api+json
          - text/plain
        condition: or

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - '"number"\s:\s"([0-9.]+)"'
# digest: 4a0a004730450221008b7d2c71084cea8d7a66ad841642e56c2fc5692b0220fca906916dd5578cbb48022016593f443bcd039bfdd6062440952d0d775b7c46eebec8c243fa8d93d214eb44:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_elasticsearch-elasticsearch-information-disclosure.yaml`](../../pocs/2025/2025_elasticsearch-elasticsearch-information-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/elasticsearch.yaml
- https://www.sentinelone.com/vulnerability-database/cve-2020-7021/
- https://discuss.elastic.co/t/elastic-search-unrestricted-information-disclosure-vulnerability-version-7-16-2/377920
- https://www.tenable.com/plugins/nessus/101025
- https://nvd.nist.gov/vuln/detail/cve-2018-3831
- https://discuss.elastic.co/t/elasticsearch-8-18-8-8-19-5-9-0-8-9-1-5-security-update-esa-2025-18/382453
- https://github.com/advisories/GHSA-62ww-4p3p-7fhj
- https://www.sentinelone.com/vulnerability-database/cve-2021-22132/
- https://access.redhat.com/security/cve/CVE-2020-7021
- https://discuss.elastic.co/t/elastic-stack-7-11-0-and-6-8-14-security-update/263915
- https://nvd.nist.gov/vuln/detail/cve-2021-22146
- https://www.rapid7.com/db/modules/auxiliary/scanner/http/elasticsearch_memory_disclosure/
- https://www.exploit-db.com/exploits/50149
