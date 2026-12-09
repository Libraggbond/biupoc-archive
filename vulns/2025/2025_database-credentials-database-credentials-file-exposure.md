---
title: 'database-credentials: Database Credentials File Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: database-credentials
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/database-credentials.yaml
biupoc_url: https://poc.biu.life/ti/aFE8Q0QFaDJBcccpyRX1f6nKsysQFRctQ2Hbpwy_qmRjcxKUN2ZorQ2g_3XYVOw2esS3Fk15iQB717uIwN1CMjTj
references:
- https://www.threatngsecurity.com/glossary/database-exposures
- https://github.com/lovasoa/SQLpage/security/advisories/GHSA-v5wf-jg37-r9m5
- https://medium.com/@jenroots/how-i-found-exposed-db-creds-on-gov-site-24588d9eb9c8
- https://www.cycognito.com/learn/exposure-management/leaked-credentials/
- https://apiiro.com/glossary/credential-leakage/
- https://thehackernews.com/2025/05/the-persistence-problem-why-exposed.html
- https://www.strac.io/blog/credential-exposure-causes-prevention
- https://vaibhavgaikwad1712.medium.com/unauthorized-access-to-the-database-due-to-exposed-jdbc-url-and-credentials-2fef1b637192
- https://securityaffairs.com/188590/hacking/12-million-exposed-env-files-reveal-widespread-security-failures.html
- https://www.scribd.com/document/750003702/nykaa
---

# database-credentials: Database Credentials File Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aFE8Q0QFaDJBcccpyRX1f6nKsysQFRctQ2Hbpwy_qmRjcxKUN2ZorQ2g_3XYVOw2esS3Fk15iQB717uIwN1CMjTj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：database-credentials
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Internal file exposed containing database credentials.

## PoC

```yaml
id: database-credentials

info:
  name: Database Credentials File Exposure
  author: Hardik-Solanki,geeknik
  severity: low
  description: Internal file exposed containing database credentials.
  reference:
    - https://github.com/maurosoria/dirsearch/blob/master/db/dicc.txt
  metadata:
    verified: true
    max-request: 1
    github-query: filename:database_credentials.inc
  tags: exposure,database,config,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/database_credentials.inc"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'DATABASE_USER'
          - 'DB_USER'
          - 'USERNAME'
          - 'USER'
        condition: or

      - type: word
        part: body
        words:
          - 'DATABASE_PASS'
          - 'DB_PASS'
          - 'PASSWORD'
          - 'PASS'
        condition: or

      - type: status
        status:
          - 200
          - 401
          - 403
        condition: or

      - type: word
        part: body
        words:
          - 'Access denied'
          - 'Unauthorized'
        condition: or
        negative: true

      - type: word
        part: header
        words:
          - 'Content-Type: text/plain'
          - 'Content-Type: application/json'
        condition: or
# digest: 490a0046304402203d64cf8cb6f33c70838febe4f395b0c28c1f0d11f2b54b5022b1d528d129a1e2022063d11c7f2bca249f73f37904ab8c43f9f156760931f471cf3bce140b2e5620ce:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_database-credentials-database-credentials-file-exposure.yaml`](../../pocs/2025/2025_database-credentials-database-credentials-file-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/database-credentials.yaml
- https://www.threatngsecurity.com/glossary/database-exposures
- https://github.com/lovasoa/SQLpage/security/advisories/GHSA-v5wf-jg37-r9m5
- https://medium.com/@jenroots/how-i-found-exposed-db-creds-on-gov-site-24588d9eb9c8
- https://www.cycognito.com/learn/exposure-management/leaked-credentials/
- https://apiiro.com/glossary/credential-leakage/
- https://thehackernews.com/2025/05/the-persistence-problem-why-exposed.html
- https://www.strac.io/blog/credential-exposure-causes-prevention
- https://vaibhavgaikwad1712.medium.com/unauthorized-access-to-the-database-due-to-exposed-jdbc-url-and-credentials-2fef1b637192
- https://securityaffairs.com/188590/hacking/12-million-exposed-env-files-reveal-widespread-security-failures.html
- https://www.scribd.com/document/750003702/nykaa
