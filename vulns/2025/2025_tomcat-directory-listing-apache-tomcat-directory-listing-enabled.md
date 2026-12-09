---
title: 'tomcat-directory-listing: Apache Tomcat - Directory Listing Enabled'
cve: ''
severity: 中危
type: ''
vendor: apache
product: Apache Tomcat
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/tomcat-directory-listing.yaml
biupoc_url: https://poc.biu.life/ti/occGyZz2B25j4dtsD14H8TlN0BTPxw11rueyJ-yHe97KsG6gb34EqjEC7LLb9oU0A-r3iGD4On7hpf9sOG8P902_mWObWk6GcZeS31XE
references:
- https://howtodoinjava.com/tomcat/tomcat-enabledisable-directory-listing/
- https://stackoverflow.com/questions/7068046/how-can-i-list-all-the-files-in-folder-on-tomcat
- https://tomcat.apache.org/tomcat-9.0-doc/default-servlet.html
- https://www.acunetix.com/blog/articles/disabling-directory-listing-web-server/
- https://dev.lucee.org/t/directory-listing-on-tomcat-not-working/2437
- https://tomcat.apache.org/tomcat-9.0-doc/config/context.html
- https://webmasters.stackexchange.com/questions/37855/tomcat-serving-static-content-with-directory-listings
- https://www.experts-exchange.com/questions/28701453/Need-to-view-directory-list-in-apache-tomcat.html
- https://cwiki.apache.org/confluence/display/httpd/DirectoryListings
- https://gist.github.com/hfknight/5707408
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:TOMCAT:DIR-LIST-INFO-DISCL.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-24813
- https://www.rapid7.com/blog/post/2025/03/19/etr-apache-tomcat-cve-2025-24813-what-you-need-to-know/
- https://www.petefreitag.com/blog/tomcat-writes-enabled/
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/directory-listing-tomcat
---

# tomcat-directory-listing: Apache Tomcat - Directory Listing Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/occGyZz2B25j4dtsD14H8TlN0BTPxw11rueyJ-yHe97KsG6gb34EqjEC7LLb9oU0A-r3iGD4On7hpf9sOG8P902_mWObWk6GcZeS31XE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Apache Tomcat
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Directory listing is enabled on the Apache Tomcat server, allowing users to view the contents of web directories.This could lead to unauthorized access to sensitive files and potential information disclosure.

## PoC

```yaml
id: tomcat-directory-listing

info:
  name: Apache Tomcat - Directory Listing Enabled
  author: oleveloper
  severity: medium
  description: |
    Directory listing is enabled on the Apache Tomcat server, allowing users to view the contents of web directories.This could lead to unauthorized access to sensitive files and potential information disclosure.
  remediation: |
    Disable directory listings by setting the listings parameter to false in the web.xml under the DefaultServlet. This helps prevent unauthorized directory browsing and protects sensitive files.
  reference:
    - https://isms.kisa.or.kr
  metadata:
    verified: true
    max-request: 1
    vendor: apache
    product: tomcat
    shodan-query: title:"Apache Tomcat"
  tags: tomcat,misconfig,listing,kisa,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Directory Listing For"
          - "<a href="
        condition: and

      - type: regex
        part: header
        regex:
          - "(?i)content-type:.*text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022026d8e5b730c31c9dae17f069527305605be084de10296ba8d1a23fe528e7507e022100a97e91e10654d7bf4b5aff7223d22a1a7eb399d3ebb01c0081dd47e28d0a1cef:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_tomcat-directory-listing-apache-tomcat-directory-listing-enabled.yaml`](../../pocs/2025/2025_tomcat-directory-listing-apache-tomcat-directory-listing-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/tomcat-directory-listing.yaml
- https://howtodoinjava.com/tomcat/tomcat-enabledisable-directory-listing/
- https://stackoverflow.com/questions/7068046/how-can-i-list-all-the-files-in-folder-on-tomcat
- https://tomcat.apache.org/tomcat-9.0-doc/default-servlet.html
- https://www.acunetix.com/blog/articles/disabling-directory-listing-web-server/
- https://dev.lucee.org/t/directory-listing-on-tomcat-not-working/2437
- https://tomcat.apache.org/tomcat-9.0-doc/config/context.html
- https://webmasters.stackexchange.com/questions/37855/tomcat-serving-static-content-with-directory-listings
- https://www.experts-exchange.com/questions/28701453/Need-to-view-directory-list-in-apache-tomcat.html
- https://cwiki.apache.org/confluence/display/httpd/DirectoryListings
- https://gist.github.com/hfknight/5707408
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:TOMCAT:DIR-LIST-INFO-DISCL.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-24813
- https://www.rapid7.com/blog/post/2025/03/19/etr-apache-tomcat-cve-2025-24813-what-you-need-to-know/
- https://www.petefreitag.com/blog/tomcat-writes-enabled/
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/directory-listing-tomcat
