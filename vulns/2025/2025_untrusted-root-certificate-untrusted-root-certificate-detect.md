---
title: 'untrusted-root-certificate: Untrusted Root Certificate - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: untrusted-root-certificate
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/ssl/untrusted-root-certificate.yaml
biupoc_url: https://poc.biu.life/ti/LJLcdutr7WxzVqCMkNmRhAhUDOMXX3H5W7Knwhv4oMyXkdO50p852rloHJVbXwaiiTrGdRxCvWMj--KkQY0xVEseEs9HzlI
references:
- https://www.scribd.com/document/750003702/nykaa
- https://www.acunetix.com/vulnerabilities/web/ssl-untrusted-root-certificate/
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/ssl-untrusted-root-certificate
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/certificates-and-public-key-infrastructure-pki/valid-root-ca-certificates-untrusted
- https://github.com/projectdiscovery/tlsx/issues/882
- https://www.threatdown.com/blog/when-you-shouldnt-trust-a-trusted-root-certificate/
- https://support.pingidentity.com/s/article/Why-a-Root-CA-is-not-trusted
- https://docs.paloaltonetworks.com/network-security/decryption/administration/troubleshooting-decryption/identify-untrusted-certificate-authority-certificates
---

# untrusted-root-certificate: Untrusted Root Certificate - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LJLcdutr7WxzVqCMkNmRhAhUDOMXX3H5W7Knwhv4oMyXkdO50p852rloHJVbXwaiiTrGdRxCvWMj--KkQY0xVEseEs9HzlI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：untrusted-root-certificate
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

A root certificate is a digital certificate issued by a trusted certificate authority that acts as a basis for other digital certificates. An untrusted root certificate is a certificate that is issued by an authority that is not trusted by the computer, and therefore cannot be used to authenticate websites or other digital certificates.

## PoC

```yaml
id: untrusted-root-certificate

info:
  name: Untrusted Root Certificate - Detect
  author: pussycat0x
  severity: low
  description: |
    A root certificate is a digital certificate issued by a trusted certificate authority that acts as a basis for other digital certificates. An untrusted root certificate is a certificate that is issued by an authority that is not trusted by the computer, and therefore cannot be used to authenticate websites or other digital certificates.
  reference:
    - https://www.sslmarket.com/ssl/trusted-and-untrusted-certificate
    - https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/ssl-untrusted-root-certificate/
  metadata:
    verified: true
    max-request: 1
  tags: ssl,tls,untrusted,vuln
ssl:
  - address: "{{Host}}:{{Port}}"
    matchers:
      - type: dsl
        dsl:
          - "untrusted == true"
# digest: 490a0046304402201421bea4f80bb55cb5ab634dc7709d225226a1e5f296a25b16fc3b63940bc10b022027cc35c34b34453267019284199b94da7460e3dfa508454c6ba7d44cf17f2869:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_untrusted-root-certificate-untrusted-root-certificate-detect.yaml`](../../pocs/2025/2025_untrusted-root-certificate-untrusted-root-certificate-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/ssl/untrusted-root-certificate.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://www.acunetix.com/vulnerabilities/web/ssl-untrusted-root-certificate/
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/ssl-untrusted-root-certificate
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/certificates-and-public-key-infrastructure-pki/valid-root-ca-certificates-untrusted
- https://github.com/projectdiscovery/tlsx/issues/882
- https://www.threatdown.com/blog/when-you-shouldnt-trust-a-trusted-root-certificate/
- https://support.pingidentity.com/s/article/Why-a-Root-CA-is-not-trusted
- https://docs.paloaltonetworks.com/network-security/decryption/administration/troubleshooting-decryption/identify-untrusted-certificate-authority-certificates
