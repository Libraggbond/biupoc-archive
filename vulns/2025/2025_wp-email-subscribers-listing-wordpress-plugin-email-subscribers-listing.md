---
title: 'wp-email-subscribers-listing: WordPress Plugin Email Subscribers Listing'
cve: ''
severity: 低危
type: ''
vendor: wordpress
product: WordPress Plugin Email Subscribers Listing
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wp-email-subscribers-listing.yaml
biupoc_url: https://poc.biu.life/ti/DOysjlm2Tme77v-JeW8BNBSDAjOUEsYksZZfGDLu3c-aYbkx6vV-khQdlGQ7J03zk-l4_BReBPb7XVoXybv8-zv_OSsXy85qNZRO4-DFRF_Itw
references:
- https://wordpress.org/plugins/email-subscribers/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wp-email-subscribers-listing.yaml
- https://www.exploit-db.com/exploits/43872
- https://www.exploit-db.com/exploits/48698
- https://wpscan.com/plugin/email-subscribers/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/email-subscribers/email-subscribers-newsletters-422-unauthenticated-file-download-w-information-disclosure
- https://nvd.nist.gov/vuln/detail/CVE-2019-19985
---

# wp-email-subscribers-listing: WordPress Plugin Email Subscribers Listing

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DOysjlm2Tme77v-JeW8BNBSDAjOUEsYksZZfGDLu3c-aYbkx6vV-khQdlGQ7J03zk-l4_BReBPb7XVoXybv8-zv_OSsXy85qNZRO4-DFRF_Itw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：WordPress Plugin Email Subscribers Listing
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Searches for sensitive directories present in the email-subscribers plugin.

## PoC

```yaml
id: wp-email-subscribers-listing

info:
  name: WordPress Plugin Email Subscribers Listing
  author: pussycat0x
  severity: low
  description: Searches for sensitive directories present in the email-subscribers plugin.
  reference:
    - https://www.exploit-db.com/ghdb/6428
  metadata:
    max-request: 1
  tags: wordpress,listing,plugin,edb,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/wp-content/plugins/email-subscribers"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Index of"
          - "wp-content/plugins/email-subscribers"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502210092fb8ebff28187fe2db9a586998db2857d55bc9bbda798915041a9a636fd1faf02203948efe397c2f412533484883ffb42f091857bcbfb552d1c8752d924daccd7b2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wp-email-subscribers-listing-wordpress-plugin-email-subscribers-listing.yaml`](../../pocs/2025/2025_wp-email-subscribers-listing-wordpress-plugin-email-subscribers-listing.yaml)


## 参考链接

- https://wordpress.org/plugins/email-subscribers/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wp-email-subscribers-listing.yaml
- https://www.exploit-db.com/exploits/43872
- https://www.exploit-db.com/exploits/48698
- https://wpscan.com/plugin/email-subscribers/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/email-subscribers/email-subscribers-newsletters-422-unauthenticated-file-download-w-information-disclosure
- https://nvd.nist.gov/vuln/detail/CVE-2019-19985
