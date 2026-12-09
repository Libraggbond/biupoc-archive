---
title: 'private-key: Private Key Detect'
cve: ''
severity: 高危
type: ''
vendor: ''
product: private-key
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/private-key.yaml
biupoc_url: https://poc.biu.life/ti/uCp4WS3hHdq7YpE9ld8ORSv9owaKoqGBSbc6ldhebUqR6esGYa0H400daxZWJeeQV8k
references:
- https://hk.jdx.dev/cli/util/detect-private-key.html
- https://www.acunetix.com/vulnerabilities/web/rsa-private-key-detected/
- https://www.tenable.com/plugins/was/115111
- https://docs.projectdiscovery.io/templates/protocols/file-examples
- https://www.sslshopper.com/certificate-key-matcher.html
- https://privatekeys.pw/
- https://www.digicert.com/blog/where-is-your-private-key
- https://www.sectigo.com/faqs/detail/How-do-I-verify-that-a-private-key-matches-a-certificate-OpenSSL-1527076112539
- https://knowledge.digicert.com/solution/verify-the-integrity-of-an-ssl-tls-certificate-and-private-key-pair
- https://www.ssltrust.com.au/ssl-tools/certificate-key-matcher
---

# private-key: Private Key Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uCp4WS3hHdq7YpE9ld8ORSv9owaKoqGBSbc6ldhebUqR6esGYa0H400daxZWJeeQV8k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：private-key
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: private-key

info:
  name: Private Key Detect
  author: gaurang,geeknik
  severity: high
  tags: file,keys,token
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "BEGIN OPENSSH PRIVATE KEY"
          - "BEGIN PRIVATE KEY"
          - "BEGIN RSA PRIVATE KEY"
          - "BEGIN DSA PRIVATE KEY"
          - "BEGIN EC PRIVATE KEY"
          - "BEGIN PGP PRIVATE KEY BLOCK"
          - "ssh-rsa"
          - "ssh-dsa"
          - "ssh-ed25519"
# digest: 4a0a0047304502203d84bdd80958e93fab396d28643588f26175a3c06c7e978b29993e028b80f37f022100f8e840ad963ba575c0fbee1ebc8479700ddb1d4bc3da274508550896f7169693:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_private-key-private-key-detect.yaml`](../../pocs/2025/2025_private-key-private-key-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/private-key.yaml
- https://hk.jdx.dev/cli/util/detect-private-key.html
- https://www.acunetix.com/vulnerabilities/web/rsa-private-key-detected/
- https://www.tenable.com/plugins/was/115111
- https://docs.projectdiscovery.io/templates/protocols/file-examples
- https://www.sslshopper.com/certificate-key-matcher.html
- https://privatekeys.pw/
- https://www.digicert.com/blog/where-is-your-private-key
- https://www.sectigo.com/faqs/detail/How-do-I-verify-that-a-private-key-matches-a-certificate-OpenSSL-1527076112539
- https://knowledge.digicert.com/solution/verify-the-integrity-of-an-ssl-tls-certificate-and-private-key-pair
- https://www.ssltrust.com.au/ssl-tools/certificate-key-matcher
