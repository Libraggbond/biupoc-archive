---
title: 'cold-fusion-cfcache-map: Discover Cold Fusion cfcache.map Files'
cve: ''
severity: 低危
type: ''
vendor: adobe
product: cold-fusion-cfcache-map
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/cold-fusion-cfcache-map.yaml
biupoc_url: https://poc.biu.life/ti/HvUdaAYE-V8POvirZopHA2QkRR95YA96I73r-NL7LnsoWnXlGkDROFnhrcxZSIQ2J9atrIgBkvlk7kIxHZCv97YaaT_v2BtTcqwFzAA
references:
- https://nuclei-templates.com/vulnerability/dast/
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:COLDFUSION:CFCACHE-MAP.html
- https://www.snort.org/rule-docs/1-903
- https://helpx.adobe.com/coldfusion/cfml-reference/coldfusion-tags/tags-c/cfcache.html
- https://github.com/danielmiessler/SecLists/blob/master/Discovery/Web-Content/CMS/ColdFusion.fuzz.txt
- https://cve.imfht.com/detail/CVE-2000-0057?lang=en
- https://www.assocsrv.ca/CFDOCS/CFML_Language_Reference/2_ColdFusion_Tags/lr2_021.htm
---

# cold-fusion-cfcache-map: Discover Cold Fusion cfcache.map Files

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HvUdaAYE-V8POvirZopHA2QkRR95YA96I73r-NL7LnsoWnXlGkDROFnhrcxZSIQ2J9atrIgBkvlk7kIxHZCv97YaaT_v2BtTcqwFzAA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：cold-fusion-cfcache-map
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Adobe Cold Fusion cfcache.map file is exposed.

## PoC

```yaml
id: cold-fusion-cfcache-map

info:
  name: Discover Cold Fusion cfcache.map Files
  author: geeknik
  severity: low
  description: Adobe Cold Fusion cfcache.map file is exposed.
  reference:
    - https://securiteam.com/windowsntfocus/5bp081f0ac/
  classification:
    cpe: cpe:2.3:a:adobe:coldfusion:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    vendor: adobe
    product: coldfusion
    shodan-query: http.component:"Adobe ColdFusion"
  tags: exposure,coldfusion,adobe,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/cfcache.map"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Mapping="
          - "SourceTimeStamp="
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100e40ed9ceac190a4d076de7a840837ca429769429c0c07f8191e6802b786d3bde0220424bf81c44493a2efc706218600ff320243e6bc7e7699594fef820ced7d464c4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cold-fusion-cfcache-map-discover-cold-fusion-cfcache-map-files.yaml`](../../pocs/2025/2025_cold-fusion-cfcache-map-discover-cold-fusion-cfcache-map-files.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/cold-fusion-cfcache-map.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:COLDFUSION:CFCACHE-MAP.html
- https://www.snort.org/rule-docs/1-903
- https://helpx.adobe.com/coldfusion/cfml-reference/coldfusion-tags/tags-c/cfcache.html
- https://github.com/danielmiessler/SecLists/blob/master/Discovery/Web-Content/CMS/ColdFusion.fuzz.txt
- https://cve.imfht.com/detail/CVE-2000-0057?lang=en
- https://www.assocsrv.ca/CFDOCS/CFML_Language_Reference/2_ColdFusion_Tags/lr2_021.htm
