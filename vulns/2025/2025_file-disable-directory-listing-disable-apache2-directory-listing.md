---
title: 'file-disable-directory-listing: Disable Apache2 Directory Listing'
cve: ''
severity: 中危
type: ''
vendor: ''
product: file disable directory listing
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/apache/file-disable-directory-listing.yaml
biupoc_url: https://poc.biu.life/ti/XjQmR4sGlIAV7Yy78JGXn3sAGHm3S4viMeu7NLTsCpVTc7anYhfPsc-JKN6TcLZO6w8zg1FBJm_B9xiKYnWBV11RnOpS1SY
references:
- https://cwiki.apache.org/confluence/display/httpd/DirectoryListings
- https://stackoverflow.com/questions/2530372/how-do-i-disable-directory-browsing
- https://www.acunetix.com/blog/articles/disabling-directory-listing-web-server/
- https://www.geeksforgeeks.org/linux-unix/how-to-disable-directory-listing-in-apache/
- https://www.invicti.com/blog/web-security/disable-directory-listing-web-servers
- https://www.simplified.guide/apache/disable-directory-listing
- https://serverfault.com/questions/241129/apache-disable-directory-listings
- https://linuxconfig.org/turn-off-directory-browsing-on-apache
- https://websistent.com/disable-directory-listing-apache-htaccess/
- https://htaccessbook.com/disable-directory-indexes/
- https://docs.vultr.com/how-to-disable-directory-browsing-on-apache
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
---

# file-disable-directory-listing: Disable Apache2 Directory Listing

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XjQmR4sGlIAV7Yy78JGXn3sAGHm3S4viMeu7NLTsCpVTc7anYhfPsc-JKN6TcLZO6w8zg1FBJm_B9xiKYnWBV11RnOpS1SY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：file disable directory listing
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Directory listing should be disabled to prevent unauthorized users from browsing server directories.

## PoC

```yaml
id: file-disable-directory-listing

info:
  name: Disable Apache2 Directory Listing
  author: pussycat0x
  severity: medium
  description: |
    Directory listing should be disabled to prevent unauthorized users from browsing server directories.
  remediation: |
    Add 'Options -Indexes' in the Apache configuration file or .htaccess file.
  reference:
    - https://httpd.apache.org/docs/2.4/mod/core.html#options
  metadata:
    verified: true
  tags: audit,config,file,apache,hardening

file:
  - extensions:
      - conf

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<Directory"
          - "<FilesMatch"
        condition: and

      - type: word
        words:
          - "Options Indexes"
        negative: true
# digest: 4b0a00483046022100f3a0ad6c0011cad86d6c5bbcf4f760c8549ea3f15e76c9ecea439817c3d1547f022100916db4313d7dba5b213350d4157b3b68f6db04f808f59271c57c8ae09531f18a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-disable-directory-listing-disable-apache2-directory-listing.yaml`](../../pocs/2025/2025_file-disable-directory-listing-disable-apache2-directory-listing.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/apache/file-disable-directory-listing.yaml
- https://cwiki.apache.org/confluence/display/httpd/DirectoryListings
- https://stackoverflow.com/questions/2530372/how-do-i-disable-directory-browsing
- https://www.acunetix.com/blog/articles/disabling-directory-listing-web-server/
- https://www.geeksforgeeks.org/linux-unix/how-to-disable-directory-listing-in-apache/
- https://www.invicti.com/blog/web-security/disable-directory-listing-web-servers
- https://www.simplified.guide/apache/disable-directory-listing
- https://serverfault.com/questions/241129/apache-disable-directory-listings
- https://linuxconfig.org/turn-off-directory-browsing-on-apache
- https://websistent.com/disable-directory-listing-apache-htaccess/
- https://htaccessbook.com/disable-directory-indexes/
- https://docs.vultr.com/how-to-disable-directory-browsing-on-apache
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
