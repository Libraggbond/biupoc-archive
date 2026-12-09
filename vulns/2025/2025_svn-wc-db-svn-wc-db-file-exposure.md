---
title: 'svn-wc-db: SVN wc.db File Exposure'
cve: ''
severity: 中危
type: ''
vendor: apache
product: svn
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/svn-wc-db.yaml
biupoc_url: https://poc.biu.life/ti/RKu2OTdnrOIzW_UOClUzPsxKL39YY5Q6UpXcUmN3yH1Hgca0NNlKXAOZ3G3eTNjKBku7zC6DBDqT1Q
references:
- https://infosecwriteups.com/exposing-source-code-via-svn-a-400-discovery-9fc54b3f3f31
- https://infosecwriteups.com/indias-aadhar-card-source-code-disclosure-via-exposed-svn-wc-db-c05519ea7761
- https://github.com/Praison001/Source-code-via-open-wc.db-file
- https://www.cyberheals.com/wp-content/uploads/2024/06/Secured-an-Exposed-SVN-wc.db-File-in-a-Multinational-Holding-Company.pdf
- https://josephkimiri.github.io/posts/svn/
- https://beaglesecurity.com/blog/vulnerability/exposed-svn-directory.html
- https://github.com/anantshri/svn-extractor
- https://www.rapid7.com/db/modules/auxiliary/scanner/http/svn_wcdb_scanner/
- https://www.acunetix.com/vulnerabilities/web/svn-detected/
- https://stackoverflow.com/questions/33434132/significance-of-file-wc-db-in-svn
---

# svn-wc-db: SVN wc.db File Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RKu2OTdnrOIzW_UOClUzPsxKL39YY5Q6UpXcUmN3yH1Hgca0NNlKXAOZ3G3eTNjKBku7zC6DBDqT1Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：svn
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SVN wc.db file is exposed.

## PoC

```yaml
id: svn-wc-db

info:
  name: SVN wc.db File Exposure
  author: Hardik-Solanki,R12W4N
  severity: medium
  description: SVN wc.db file is exposed.
  reference:
    - https://github.com/maurosoria/dirsearch/blob/master/db/dicc.txt
    - https://github.com/rapid7/metasploit-framework/blob/master//modules/auxiliary/scanner/http/svn_wcdb_scanner.rb
    - https://infosecwriteups.com/indias-aadhar-card-source-code-disclosure-via-exposed-svn-wc-db-c05519ea7761
  classification:
    cpe: cpe:2.3:a:apache:subversion:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: apache
    product: subversion
    google-query: intitle:"index of" "wc.db"
  tags: msf,exposure,svn,config,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.svn/wc.db"
      - "{{BaseURL}}/wc.db"

    stop-at-first-match: true
    max-size: 10000

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'SQLite format'
          - 'WCROOT'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100be0f47d2126fe4ea476a980f78fa045ab6d163e2f25a70a19c4d26e47693471c02206100247ce31796913a6510935187322c705ee858d460eb39a7c1f4f9a9ba494f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_svn-wc-db-svn-wc-db-file-exposure.yaml`](../../pocs/2025/2025_svn-wc-db-svn-wc-db-file-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/svn-wc-db.yaml
- https://infosecwriteups.com/exposing-source-code-via-svn-a-400-discovery-9fc54b3f3f31
- https://infosecwriteups.com/indias-aadhar-card-source-code-disclosure-via-exposed-svn-wc-db-c05519ea7761
- https://github.com/Praison001/Source-code-via-open-wc.db-file
- https://www.cyberheals.com/wp-content/uploads/2024/06/Secured-an-Exposed-SVN-wc.db-File-in-a-Multinational-Holding-Company.pdf
- https://josephkimiri.github.io/posts/svn/
- https://beaglesecurity.com/blog/vulnerability/exposed-svn-directory.html
- https://github.com/anantshri/svn-extractor
- https://www.rapid7.com/db/modules/auxiliary/scanner/http/svn_wcdb_scanner/
- https://www.acunetix.com/vulnerabilities/web/svn-detected/
- https://stackoverflow.com/questions/33434132/significance-of-file-wc-db-in-svn
