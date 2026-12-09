---
title: 'expired-ssl: Expired SSL Certificate'
cve: ''
severity: 低危
type: ''
vendor: ''
product: expired-ssl
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/ssl/expired-ssl.yaml
biupoc_url: https://poc.biu.life/ti/USj1yEsjXXmYOuRhZ47vJejxuxc77v_fn8uXDTnSuQpm_f0QFQfscq0n-HT74CAStY5Qtb6-ng
references:
- https://www.crowdstrike.com/en-us/blog/the-risks-of-expired-ssl-certificates/
- https://sematext.com/glossary/ssl-certificate-expiration/
- https://www.keyfactor.com/blog/the-low-stress-way-to-fix-an-expired-ssl-certificate/
- https://www.sectigo.com/blog/ssl-certificate-expired
- https://www.ssl.com/sample-valid-revoked-and-expired-ssl-tls-certificates/
- https://www.globalsign.com/en/blog/everything-you-need-to-know-about-ssl-tls-certificate-expiry
- https://www.godaddy.com/help/what-happens-when-my-certificate-expires-559
- https://www.reflectiz.com/blog/expired-ssl-certificates/
- https://www.thesslstore.com/blog/what-happens-when-your-ssl-certificate-expires/
- https://www.cscdbs.com/en/resources/expired-ssl-certificates/
- https://www.upguard.com/blog/what-is-ssl-certificate-expiration
- https://www.sslchecker.com/sslchecker
---

# expired-ssl: Expired SSL Certificate

> 数据来源：[BiuPoC](https://poc.biu.life/ti/USj1yEsjXXmYOuRhZ47vJejxuxc77v_fn8uXDTnSuQpm_f0QFQfscq0n-HT74CAStY5Qtb6-ng) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：expired-ssl
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

After an SSL certificate expires, you will no longer be able to communicate over a secure, encrypted HTTPS connection.

## PoC

```yaml
id: expired-ssl

info:
  name: Expired SSL Certificate
  author: pdteam
  severity: low
  description: |
    After an SSL certificate expires, you will no longer be able to communicate over a secure, encrypted HTTPS connection.
  remediation: |
    Purchase or generate a new SSL/TLS certificate to replace the existing one.
  reference:
    - https://www.acunetix.com/vulnerabilities/web/tls-ssl-certificate-about-to-expire/
  metadata:
    max-request: 1
  tags: ssl,tls,vuln
ssl:
  - address: "{{Host}}:{{Port}}"
    matchers:
      - type: dsl
        dsl:
          - "expired == true"

    extractors:
      - type: kval
        kval:
          - "not_after"
# digest: 4a0a00473045022066ae45efbf1bb3b7a6b523ffee2a38599594d8331ebaef499401b658b33ccfee022100bb8949035aea46c01b0a33f271b33faf17fa55b1a82dfb94706f402f98819c29:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_expired-ssl-expired-ssl-certificate.yaml`](../../pocs/2025/2025_expired-ssl-expired-ssl-certificate.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/ssl/expired-ssl.yaml
- https://www.crowdstrike.com/en-us/blog/the-risks-of-expired-ssl-certificates/
- https://sematext.com/glossary/ssl-certificate-expiration/
- https://www.keyfactor.com/blog/the-low-stress-way-to-fix-an-expired-ssl-certificate/
- https://www.sectigo.com/blog/ssl-certificate-expired
- https://www.ssl.com/sample-valid-revoked-and-expired-ssl-tls-certificates/
- https://www.globalsign.com/en/blog/everything-you-need-to-know-about-ssl-tls-certificate-expiry
- https://www.godaddy.com/help/what-happens-when-my-certificate-expires-559
- https://www.reflectiz.com/blog/expired-ssl-certificates/
- https://www.thesslstore.com/blog/what-happens-when-your-ssl-certificate-expires/
- https://www.cscdbs.com/en/resources/expired-ssl-certificates/
- https://www.upguard.com/blog/what-is-ssl-certificate-expiration
- https://www.sslchecker.com/sslchecker
