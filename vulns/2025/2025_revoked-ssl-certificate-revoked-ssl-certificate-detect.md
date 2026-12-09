---
title: 'revoked-ssl-certificate: Revoked SSL Certificate - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Revoked SSL Certificate
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/ssl/revoked-ssl-certificate.yaml
biupoc_url: https://poc.biu.life/ti/7bnP2ifXc8zezxzcbp_-QFzkkdrP3BCQKf57opCDnkyxkhFOqLvdJhbDQLBgsMBwr0D6LNUZpR48-alOVSe9e25DJRU
references:
- https://cloud.projectdiscovery.io/public/revoked-ssl-certificate
- https://github.com/projectdiscovery/nuclei-templates/issues/12409
- https://www.tenable.com/plugins/nnm/5835
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/revoked-ssl-certificate
- https://www.acunetix.com/vulnerabilities/web/revoked-ssl-certificate/
- https://revoked.grc.com/
- https://www.ssl.com/sample-valid-revoked-and-expired-ssl-tls-certificates/
- https://knowledge.digicert.com/general-information/ocsp-crl-revoked-ssl-certificates
- https://www.michalspacek.com/check-tls-certificate-revocation-with-ssl-labs-crt.sh-openssl
---

# revoked-ssl-certificate: Revoked SSL Certificate - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7bnP2ifXc8zezxzcbp_-QFzkkdrP3BCQKf57opCDnkyxkhFOqLvdJhbDQLBgsMBwr0D6LNUZpR48-alOVSe9e25DJRU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Revoked SSL Certificate
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Certificate revocation is the act of invalidating a TLS/SSL before its scheduled expiration date. A certificate should be revoked immediately when its private key shows signs of being compromised. It should also be revoked when the domain for which it was issued is no longer operational.

## PoC

```yaml
id: revoked-ssl-certificate

info:
  name: Revoked SSL Certificate - Detect
  author: pussycat0x
  severity: low
  description: |
    Certificate revocation is the act of invalidating a TLS/SSL before its scheduled expiration date. A certificate should be revoked immediately when its private key shows signs of being compromised. It should also be revoked when the domain for which it was issued is no longer operational.
  reference:
    - https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/revoked-ssl-certificate/
    - https://www.tenable.com/plugins/nnm/5837
  metadata:
    max-request: 1
  tags: ssl,tls,revoked,vuln

ssl:
  - address: "{{Host}}:{{Port}}"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - "revoked == true"

      - type: dsl
        dsl:
          - "expired == true"
        negative: true
# digest: 4a0a0047304502206d1341c71a08fe25dbcbf4527b57a7de00fff11b2bffc42d0fbcb2c4a91fa7ef022100bc742b72b1621451696a673589c1c775be01a9d9954e100c058aee8411b5863e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_revoked-ssl-certificate-revoked-ssl-certificate-detect.yaml`](../../pocs/2025/2025_revoked-ssl-certificate-revoked-ssl-certificate-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/ssl/revoked-ssl-certificate.yaml
- https://cloud.projectdiscovery.io/public/revoked-ssl-certificate
- https://github.com/projectdiscovery/nuclei-templates/issues/12409
- https://www.tenable.com/plugins/nnm/5835
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/revoked-ssl-certificate
- https://www.acunetix.com/vulnerabilities/web/revoked-ssl-certificate/
- https://revoked.grc.com/
- https://www.ssl.com/sample-valid-revoked-and-expired-ssl-tls-certificates/
- https://knowledge.digicert.com/general-information/ocsp-crl-revoked-ssl-certificates
- https://www.michalspacek.com/check-tls-certificate-revocation-with-ssl-labs-crt.sh-openssl
