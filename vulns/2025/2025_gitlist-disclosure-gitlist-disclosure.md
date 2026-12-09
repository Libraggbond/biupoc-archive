---
title: 'gitlist-disclosure: GitList Disclosure'
cve: ''
severity: 低危
type: ''
vendor: gitlist
product: GitList
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/gitlist-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/nrDcENTDcy_zHrN1sbWIwwDatbMxHQMQ8OIuta53GNQpuWLzKCU1B9D3kAL0_UUrnORNR_E
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/gitlist-disclosure.yaml
- https://s4e.io/tools/gitlist-disclosure-misconfiguration-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://www.cvedetails.com/cve/CVE-2014-4511/
- https://www.exploit-db.com/exploits/33990
---

# gitlist-disclosure: GitList Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nrDcENTDcy_zHrN1sbWIwwDatbMxHQMQ8OIuta53GNQpuWLzKCU1B9D3kAL0_UUrnORNR_E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：GitList
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

GitList is exposed.

## PoC

```yaml
id: gitlist-disclosure

info:
  name: GitList Disclosure
  author: dhiyaneshDK
  severity: low
  description: GitList is exposed.
  classification:
    cpe: cpe:2.3:a:gitlist:gitlist:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    vendor: gitlist
    product: gitlist
    shodan-query: title:"GitList"
  tags: gitlist,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'GitList</title>'

      - type: status
        status:
          - 200
# digest: 4b0a004830460221009b4ccceed0de0c9fc42f45430070480f42ae63aac91b7e03b19210441f944ec702210090d90bbc0250200db9ef667dc52ab31dcb268fd19246981df92d68a0e8369092:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gitlist-disclosure-gitlist-disclosure.yaml`](../../pocs/2025/2025_gitlist-disclosure-gitlist-disclosure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/gitlist-disclosure.yaml
- https://s4e.io/tools/gitlist-disclosure-misconfiguration-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://www.cvedetails.com/cve/CVE-2014-4511/
- https://www.exploit-db.com/exploits/33990
