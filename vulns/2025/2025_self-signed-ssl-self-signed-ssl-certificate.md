---
title: 'self-signed-ssl: Self Signed SSL Certificate'
cve: ''
severity: 低危
type: ''
vendor: ''
product: self-signed-ssl
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/ssl/self-signed-ssl.yaml
biupoc_url: https://poc.biu.life/ti/MeYKGQC2QQCC7jVy0GIunOkf1Bu8UaVxCWQrlju0H38q5WwY-zg4foj0UQLpma7KY6qPFQYF-wcRug6khChY
references:
- https://devcenter.heroku.com/articles/ssl-certificate-self
- https://stackoverflow.com/questions/10175812/how-can-i-generate-a-self-signed-ssl-certificate-using-openssl
- https://www.sectigo.com/blog/what-is-a-self-signed-certificate
- https://en.wikipedia.org/wiki/Self-signed_certificate
- https://www.ssl.com/article/ssl-tls-self-signed-certificates/
- https://medium.com/@tbusser/creating-a-browser-trusted-self-signed-ssl-certificate-2709ce43fd15
- https://github.com/Vinalti/Self-Signed-Certificates-Generator
- https://github.com/commenthol/self-signed-certs
- https://deliciousbrains.com/ssl-certificate-authority-for-local-https-development/
- https://www.keyfactor.com/blog/self-signed-certificate-risks/
---

# self-signed-ssl: Self Signed SSL Certificate

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MeYKGQC2QQCC7jVy0GIunOkf1Bu8UaVxCWQrlju0H38q5WwY-zg4foj0UQLpma7KY6qPFQYF-wcRug6khChY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：self-signed-ssl
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

self-signed certificates are public key certificates that are not issued by a certificate authority. These self-signedcertificates are easy to make and do not cost money. However, they do not provide any trust value.

## PoC

```yaml
id: self-signed-ssl

info:
  name: Self Signed SSL Certificate
  author: righettod,pdteam
  severity: low
  description: |
    self-signed certificates are public key certificates that are not issued by a certificate authority. These self-signed
    certificates are easy to make and do not cost money. However, they do not provide any trust value.
  remediation: |
    Purchase or generate a proper SSL certificate for this service.
  reference:
    - https://www.rapid7.com/db/vulnerabilities/ssl-self-signed-certificate/
  metadata:
    max-request: 1
  tags: ssl,tls,self-signed,vuln
ssl:
  - address: "{{Host}}:{{Port}}"
    matchers:
      - type: dsl
        dsl:
          - "self_signed == true"
# digest: 490a0046304402204c2bfe6d8831e27c0060fedb268973c76322562f690a64cc99a6fc27ec08db0c022079014f5cc22bfaed7b345b5581959b1f2afc72e3568f0c6480a9952dd9e26557:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_self-signed-ssl-self-signed-ssl-certificate.yaml`](../../pocs/2025/2025_self-signed-ssl-self-signed-ssl-certificate.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/ssl/self-signed-ssl.yaml
- https://devcenter.heroku.com/articles/ssl-certificate-self
- https://stackoverflow.com/questions/10175812/how-can-i-generate-a-self-signed-ssl-certificate-using-openssl
- https://www.sectigo.com/blog/what-is-a-self-signed-certificate
- https://en.wikipedia.org/wiki/Self-signed_certificate
- https://www.ssl.com/article/ssl-tls-self-signed-certificates/
- https://medium.com/@tbusser/creating-a-browser-trusted-self-signed-ssl-certificate-2709ce43fd15
- https://github.com/Vinalti/Self-Signed-Certificates-Generator
- https://github.com/commenthol/self-signed-certs
- https://deliciousbrains.com/ssl-certificate-authority-for-local-https-development/
- https://www.keyfactor.com/blog/self-signed-certificate-risks/
