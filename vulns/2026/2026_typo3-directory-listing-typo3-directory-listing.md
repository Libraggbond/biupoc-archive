---
title: 'typo3-directory-listing: Typo3 Directory Listing'
cve: ''
severity: 低危
type: ''
vendor: ''
product: typo3-directory-listing
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/typo3-directory-listing.yaml
biupoc_url: https://poc.biu.life/ti/qvq73pbMH2xOS6-WaXe0OhJiN4LXqVzXegBMKEa5hq1Zovb6koOfY9LRw41oiiy55cMxaC_AQo7x7Bc
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/typo3-directory-listing.yaml
- https://pentest-tools.com/vulnerabilities-exploits/typo3-directory-listing_28689
- https://github.com/crypt0rr/typo3enum
- https://docs.typo3.org/m/typo3/reference-coreapi/main/en-us/Administration/DirectoryStructure/Index.html
- https://extensions.typo3.org/extension/file_list
---

# typo3-directory-listing: Typo3 Directory Listing

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qvq73pbMH2xOS6-WaXe0OhJiN4LXqVzXegBMKEa5hq1Zovb6koOfY9LRw41oiiy55cMxaC_AQo7x7Bc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：typo3-directory-listing
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detects directory listing enabled on the TYPO3 temp directory. The typo3temp folder contains cached files, compiled assets, and temporary data that may reveal sensitive information about the application structure and configuration.

## PoC

```yaml
id: typo3-directory-listing

info:
  name: Typo3 Directory Listing
  author: theamanrawat
  severity: low
  description: |
    Detects directory listing enabled on the TYPO3 temp directory. The typo3temp folder contains cached files, compiled assets, and temporary data that may reveal sensitive information about the application structure and configuration.
  reference:
    - https://docs.typo3.org/m/typo3/reference-coreapi/main/en-us/ExtensionArchitecture/FileStructure/Index.html
  metadata:
    shodan-query: http.component:"typo3"
  tags: typo3,directory-listing,exposure,vuln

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
      - "{{BaseURL}}/typo3temp/"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Index of /typo3temp"
          - "Last modified"
          - "Parent Directory"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100f5f13c83809145a71ea478b6c20175f9b2fcdef9ab90a129b582e32b5aa628170220410fb3ec8cb6344ab7bdecf605d748e068bab29bd2d9a4b5d6c62c70444bb9ba:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_typo3-directory-listing-typo3-directory-listing.yaml`](../../pocs/2026/2026_typo3-directory-listing-typo3-directory-listing.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/typo3-directory-listing.yaml
- https://pentest-tools.com/vulnerabilities-exploits/typo3-directory-listing_28689
- https://github.com/crypt0rr/typo3enum
- https://docs.typo3.org/m/typo3/reference-coreapi/main/en-us/Administration/DirectoryStructure/Index.html
- https://extensions.typo3.org/extension/file_list
