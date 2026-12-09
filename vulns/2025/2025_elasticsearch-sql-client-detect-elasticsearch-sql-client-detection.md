---
title: 'elasticsearch-sql-client-detect: Elasticsearch - SQL Client Detection'
cve: ''
severity: 低危
type: ''
vendor: elastic
product: Elasticsearch
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/elasticsearch-sql-client-detect.yaml
biupoc_url: https://poc.biu.life/ti/5Af9FN8oHYYo1ZxLro4V0LTyGC6dWwhchwsF4djDzHzBn0iVN3GAw6oEqkA_Utrx2vZBUwj5x4HRAZxAxkSpM7HC_v06HHlX7UGE8fw
references:
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/elasticsearch-sql-client-detect.yaml
- https://pentest-tools.com/vulnerabilities-exploits/elasticsearch-sql-client_26989
- https://www.elastic.co/docs/reference/query-languages/sql/sql-client-apps
- https://www.elastic.co/docs/explore-analyze/query-filter/languages/sql
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/elasticsearch/elasticsearch-sql-client-detect.yaml
---

# elasticsearch-sql-client-detect: Elasticsearch - SQL Client Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5Af9FN8oHYYo1ZxLro4V0LTyGC6dWwhchwsF4djDzHzBn0iVN3GAw6oEqkA_Utrx2vZBUwj5x4HRAZxAxkSpM7HC_v06HHlX7UGE8fw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Elasticsearch
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Elasticsearch detected SQL client.

## PoC

```yaml
id: elasticsearch-sql-client-detect

info:
  name: Elasticsearch - SQL Client Detection
  author: pussycat0x
  severity: low
  description: Elasticsearch detected SQL client.
  classification:
    cpe: cpe:2.3:a:elastic:elasticsearch:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    vendor: elastic
    product: elasticsearch
    shodan-query: http.title:"Elasticsearch-sql client"
  tags: elasticsearch,tech,sql,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>Elasticsearch-sql client</title>'
        part: body

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100fc913c6f75c15d7c7691607984babfae6a74d31fc18106878587d55f61923312022100a2919fa9f9022a366228ac18bd320c1cc29087f31e172b4f7dcd4f4b27471b01:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_elasticsearch-sql-client-detect-elasticsearch-sql-client-detection.yaml`](../../pocs/2025/2025_elasticsearch-sql-client-detect-elasticsearch-sql-client-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/elasticsearch-sql-client-detect.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/elasticsearch-sql-client-detect.yaml
- https://pentest-tools.com/vulnerabilities-exploits/elasticsearch-sql-client_26989
- https://www.elastic.co/docs/reference/query-languages/sql/sql-client-apps
- https://www.elastic.co/docs/explore-analyze/query-filter/languages/sql
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/elasticsearch/elasticsearch-sql-client-detect.yaml
