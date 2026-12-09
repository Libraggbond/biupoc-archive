---
title: 'awstats-listing: AWStats Listing'
cve: ''
severity: 低危
type: ''
vendor: ''
product: AWStats
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aws/awstats-listing.yaml
biupoc_url: https://poc.biu.life/ti/XphyEPnaNUBDPjvf9umFrS0ydK8Fwe-oWs9q69e1KG_jkefuVSbXch5YmfL5oXxl9w
references:
- https://pentest-tools.com/vulnerabilities-exploits/awstats-listing_24775
- https://fatgalah.com.au/blog/1-way-to-stop-the-spammers-showing-up-in-my-stats
- https://ipvm.com/discussions/pub-accuses-rivals-of-lying-exposes-their-own
- https://forum.virtualmin.com/t/proftp-question-problem/43294
- https://awstats.sourceforge.io/
- https://awstats.sourceforge.io/docs/awstats_what.html
- https://github.com/eldy/awstats
- https://wiki.archlinux.org/title/AWStats
---

# awstats-listing: AWStats Listing

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XphyEPnaNUBDPjvf9umFrS0ydK8Fwe-oWs9q69e1KG_jkefuVSbXch5YmfL5oXxl9w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：AWStats
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Searches for exposed awstats Internal Information.

## PoC

```yaml
id: awstats-listing

info:
  name: AWStats Listing
  author: tess
  severity: low
  description: Searches for exposed awstats Internal Information.
  metadata:
    max-request: 1
  tags: misconfig,aws,exposure,amazon,awstats,oss,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/awstats/data"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Index of /awstats/data/'
          - '">awstats'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450220532e50d149587f4b65826bf2d909dadafa391472b8e433b03ee2eeab88274fe6022100a17a57d1e224a776174f0fafd828cf586318234100b5b774f878d1e311caa4fe:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_awstats-listing-awstats-listing.yaml`](../../pocs/2025/2025_awstats-listing-awstats-listing.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aws/awstats-listing.yaml
- https://pentest-tools.com/vulnerabilities-exploits/awstats-listing_24775
- https://fatgalah.com.au/blog/1-way-to-stop-the-spammers-showing-up-in-my-stats
- https://ipvm.com/discussions/pub-accuses-rivals-of-lying-exposes-their-own
- https://forum.virtualmin.com/t/proftp-question-problem/43294
- https://awstats.sourceforge.io/
- https://awstats.sourceforge.io/docs/awstats_what.html
- https://github.com/eldy/awstats
- https://wiki.archlinux.org/title/AWStats
