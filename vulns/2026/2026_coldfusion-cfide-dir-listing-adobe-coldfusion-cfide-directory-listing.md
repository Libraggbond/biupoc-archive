---
title: 'coldfusion-cfide-dir-listing: Adobe ColdFusion CFIDE - Directory Listing'
cve: ''
severity: 中危
type: ''
vendor: adobe
product: coldfusion
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/adobe/coldfusion-cfide-dir-listing.yaml
biupoc_url: https://poc.biu.life/ti/F-jIJ0FAESX93omJPtQul5ylOEYJlDnrEIspl7CUJH6zy5HfDYmfIHLv4J2k9LMx7eRRmjCXW9GqfF6VvAkCW8PmdwVQR_N9p-G9uC3FlTclswZEXe_ppw
references:
- https://pentest-tools.com/vulnerabilities-exploits/adobe-coldfusion-cfide-directory-listing_28704
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/coldfusion-cfide-dir-listing.yaml
- https://www.exploit-db.com/exploits/14641
- https://nvd.nist.gov/vuln/detail/CVE-2010-2861
- https://github.com/vulhub/vulhub/blob/master/coldfusion/CVE-2010-2861/README.md
- https://helpx.adobe.com/coldfusion/cfml-reference/coldfusion-functions/functions-c-d/DirectoryList.html
- https://coldfusionmuse.com/index.cfm/2013/5/9/sub.zero.coldfusion
- https://www.rapid7.com/blog/post/2023/07/11/cve-2023-29298-adobe-coldfusion-access-control-bypass/
- https://coldfusioncentral.com/fix-missing-cfide-folder-errors/
---

# coldfusion-cfide-dir-listing: Adobe ColdFusion CFIDE - Directory Listing

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F-jIJ0FAESX93omJPtQul5ylOEYJlDnrEIspl7CUJH6zy5HfDYmfIHLv4J2k9LMx7eRRmjCXW9GqfF6VvAkCW8PmdwVQR_N9p-G9uC3FlTclswZEXe_ppw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：coldfusion
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected Adobe ColdFusion CFIDE directory listing was exposed. This can reveal sensitive files and subdirectories including administrator interfaces, scripts, and application components.

## PoC

```yaml
id: coldfusion-cfide-dir-listing

info:
  name: Adobe ColdFusion CFIDE - Directory Listing
  author: 0x_Akoko
  severity: medium
  description: |
    Detected Adobe ColdFusion CFIDE directory listing was exposed. This can reveal sensitive files and subdirectories including administrator interfaces, scripts, and application components.
  reference:
    - https://helpx.adobe.com/coldfusion/kb/securing-coldfusion.html
    - https://www.carnal0wnage.com/papers/LARES-ColdFusion.pdf
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-548
  metadata:
    max-request: 1
    verified: true
    shodan-query: http.title:"Index of" http.html:"CFIDE"
    fofa-query: title="Index of" && body="CFIDE"
  tags: misconfig,coldfusion,adobe,exposure,listing,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/CFIDE/"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "Index of", "CFIDE")'
          - 'contains_any(body, "administrator", "scripts", "componentutils", "wizards", "adminapi")'
        condition: and
# digest: 4a0a0047304502206ffc8172aeefce4ca9ac7844e40b44bf3fc68dd6bc2268becf0807bf4b110591022100870ca4db9beb8637fb2e9e7a04b1a040bcd4efb07ad0398e5c7a6fe5d52a4d6b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_coldfusion-cfide-dir-listing-adobe-coldfusion-cfide-directory-listing.yaml`](../../pocs/2026/2026_coldfusion-cfide-dir-listing-adobe-coldfusion-cfide-directory-listing.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/adobe/coldfusion-cfide-dir-listing.yaml
- https://pentest-tools.com/vulnerabilities-exploits/adobe-coldfusion-cfide-directory-listing_28704
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/coldfusion-cfide-dir-listing.yaml
- https://www.exploit-db.com/exploits/14641
- https://nvd.nist.gov/vuln/detail/CVE-2010-2861
- https://github.com/vulhub/vulhub/blob/master/coldfusion/CVE-2010-2861/README.md
- https://helpx.adobe.com/coldfusion/cfml-reference/coldfusion-functions/functions-c-d/DirectoryList.html
- https://coldfusionmuse.com/index.cfm/2013/5/9/sub.zero.coldfusion
- https://www.rapid7.com/blog/post/2023/07/11/cve-2023-29298-adobe-coldfusion-access-control-bypass/
- https://coldfusioncentral.com/fix-missing-cfide-folder-errors/
