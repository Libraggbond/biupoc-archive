---
title: 'drupal-directory-listing: Drupal Directory Listing'
cve: ''
severity: 低危
type: ''
vendor: drupal
product: Drupal Directory Listing
published: '2026-01-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/drupal-directory-listing.yaml
biupoc_url: https://poc.biu.life/ti/iHAL5oOq6f6tVIjW8FjTJMKNQh212cNHfsXuIlWatPwfyrt29d0oQSRdtzw8hUeW9hkApNAP3Paighly
references:
- https://pentest-tools.com/vulnerabilities-exploits/drupal-directory-listing_28514
- https://s4e.io/tools/drupal-directory-listing-detection-scanner
- https://www.drupal.org/project/directory
- https://www.drupal.org/project/filebrowser
- https://themeforest.net/item/bizreview-directory-listing-drupal-theme/8231637
- https://themeforest.net/item/lozin-directory-listing-drupal-8-theme/22855094
- https://www.drupal.org/docs/getting-started/understanding-drupal/directory-structure
- https://www.webwash.net/how-to-build-directory-using-drupal-8/
- https://docs.localgovdrupal.org/content/features/directories.html
- https://www.drupalthemes.io/drupal-themes/directory-listing
---

# drupal-directory-listing: Drupal Directory Listing

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iHAL5oOq6f6tVIjW8FjTJMKNQh212cNHfsXuIlWatPwfyrt29d0oQSRdtzw8hUeW9hkApNAP3Paighly) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Drupal Directory Listing
- **收录日期**：2026-01-09
- **PoC 状态**：Public

## 描述

Detects enabled directory listing on Drupal installations that may expose sensitive files and directory structures.

## PoC

```yaml
id: drupal-directory-listing

info:
  name: Drupal Directory Listing
  author: ritikchaddha
  severity: low
  description: Detects enabled directory listing on Drupal installations that may expose sensitive files and directory structures.
  reference:
    - https://www.drupal.org/
    - https://www.drupal.org/docs/security-in-drupal
  metadata:
    shodan-query: http.component:"Drupal"
  tags: drupal,directory-listing,exposure,vuln

flow: http(1) && http(2)

http:
  - raw:
      - |
        GET / HTTP/1.1
        Host: {{Hostname}}

    matchers:
      - type: dsl
        dsl:
          - '!contains_all(body, "Index of /", "PARENTDIR")'
        internal: true

  - method: GET
    path:
      - "{{BaseURL}}/sites/"
      - "{{BaseURL}}/modules/"
      - "{{BaseURL}}/themes/"
      - "{{BaseURL}}/profiles/"
      - "{{BaseURL}}/includes/"
      - "{{BaseURL}}/misc/"
      - "{{BaseURL}}/scripts/"
      - "{{BaseURL}}/core/"
      - "{{BaseURL}}/vendor/"
      - "{{BaseURL}}/libraries/"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Index of /"
          - "Last modified"
          - "Parent Directory"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402203b9a282c28bdc26488c28b61d5644049a508c9d56723168c2e239226937fef5802206908296cbfce91b5e12b5bc1c83270e951564e48b9de5cf3eb8003a7cc7647c0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_drupal-directory-listing-drupal-directory-listing.yaml`](../../pocs/2026/2026_drupal-directory-listing-drupal-directory-listing.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/drupal-directory-listing.yaml
- https://pentest-tools.com/vulnerabilities-exploits/drupal-directory-listing_28514
- https://s4e.io/tools/drupal-directory-listing-detection-scanner
- https://www.drupal.org/project/directory
- https://www.drupal.org/project/filebrowser
- https://themeforest.net/item/bizreview-directory-listing-drupal-theme/8231637
- https://themeforest.net/item/lozin-directory-listing-drupal-8-theme/22855094
- https://www.drupal.org/docs/getting-started/understanding-drupal/directory-structure
- https://www.webwash.net/how-to-build-directory-using-drupal-8/
- https://docs.localgovdrupal.org/content/features/directories.html
- https://www.drupalthemes.io/drupal-themes/directory-listing
