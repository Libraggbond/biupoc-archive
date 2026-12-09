---
title: 'alfacgiapi-wordpress: alfacgiapi'
cve: ''
severity: 低危
type: ''
vendor: wordpress
product: alfacgiapi wordpress
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/alfacgiapi-wordpress.yaml
biupoc_url: https://poc.biu.life/ti/866eoEFv6clOeieV9NYSh0zuL1FkI9Gg0m-BuB7y2ASu4WVT3gU7eS2WXjKDyCdgMA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/alfacgiapi-wordpress.yaml
- https://s4e.io/tools/alfacgiapi-directory-listing
- https://pentest-tools.com/vulnerabilities-exploits/alfacgiapi_25842
- https://wordpress.org/support/topic/alpha_data-directory-looks-like-it-was-added-by-a-hacker/
- https://cybercloud.upb.ro/blog/forensic-analysis-wordpress/
- https://www.reddit.com/r/laravel/comments/ynmc5h/malicious_files_found_in_laravel_project_public/
- https://laracasts.com/discuss/channels/laravel/laravel-app-compromised-by-alfa
- https://wpscan.com/blog/identifying-traffic-from-shell-finder-bots/
- https://www.greynoise.io/resources/noiseletter-may-2024
- https://www.trendmicro.com/en_us/research/19/l/looking-into-attacks-and-techniques-used-against-wordpress-sites.html
- https://www.exploit-db.com/ghdb/6999
---

# alfacgiapi-wordpress: alfacgiapi

> 数据来源：[BiuPoC](https://poc.biu.life/ti/866eoEFv6clOeieV9NYSh0zuL1FkI9Gg0m-BuB7y2ASu4WVT3gU7eS2WXjKDyCdgMA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：alfacgiapi wordpress
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Searches for sensitive directories present in the alfacgiapi plugin.

## PoC

```yaml
id: alfacgiapi-wordpress

info:
  name: alfacgiapi
  author: pussycat0x
  severity: low
  description: Searches for sensitive directories present in the alfacgiapi plugin.
  reference:
    - https://www.exploit-db.com/ghdb/6999
  metadata:
    max-request: 4
  tags: wordpress,listing,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/wp-includes/ALFA_DATA/"
      - "{{BaseURL}}/wp-content/uploads/alm_templates/ALFA_DATA/alfacgiapi/"
      - "{{BaseURL}}/ALFA_DATA/alfacgiapi/"
      - "{{BaseURL}}/cgi-bin/ALFA_DATA/alfacgiapi/"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Index of"

      - type: word
        words:
          - "/wp-content/plugins/"
          - "/wp-includes/ALFA_DATA/"
          - "/ALFA_DATA/alfacgiapi/"
          - "/cgi-bin/ALFA_DATA/alfacgiapi/"
        condition: or

      - type: status
        status:
          - 200
# digest: 490a004630440220577068de2d059d6a69b5c8031fbefad3c12009062041c118b3a110e48ffc127502204f679951124d14b6baeb876b4dc91f8d03f6a7956aba0f9c2b112078bbe33022:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_alfacgiapi-wordpress-alfacgiapi.yaml`](../../pocs/2025/2025_alfacgiapi-wordpress-alfacgiapi.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/alfacgiapi-wordpress.yaml
- https://s4e.io/tools/alfacgiapi-directory-listing
- https://pentest-tools.com/vulnerabilities-exploits/alfacgiapi_25842
- https://wordpress.org/support/topic/alpha_data-directory-looks-like-it-was-added-by-a-hacker/
- https://cybercloud.upb.ro/blog/forensic-analysis-wordpress/
- https://www.reddit.com/r/laravel/comments/ynmc5h/malicious_files_found_in_laravel_project_public/
- https://laracasts.com/discuss/channels/laravel/laravel-app-compromised-by-alfa
- https://wpscan.com/blog/identifying-traffic-from-shell-finder-bots/
- https://www.greynoise.io/resources/noiseletter-may-2024
- https://www.trendmicro.com/en_us/research/19/l/looking-into-attacks-and-techniques-used-against-wordpress-sites.html
- https://www.exploit-db.com/ghdb/6999
