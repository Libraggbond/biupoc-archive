---
title: 'aws-secret-key: AWS Secret Key'
cve: ''
severity: ''
type: ''
vendor: ''
product: AWS Secret Key
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/amazon/aws-secret-key.yaml
biupoc_url: https://poc.biu.life/ti/Y2ppB4E8EIr4lYZHdRoblKjKBusBUlJoEUDy6eZI_B4Rqb8LMMP7boeM2dDN1bBYQYQ
references:
- https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html
- https://aws.amazon.com/blogs/security/wheres-my-secret-access-key/
- https://repost.aws/questions/QUERTTJQUyTR-ySqZ8dAKx5Q/how-do-i-see-the-access-key-secret-access-key
- https://aws.amazon.com/secrets-manager/
- https://docs.aws.amazon.com/secretsmanager/latest/userguide/create_secret.html
- https://k21academy.com/aws-cloud/create-access-and-secret-keys-in-aws/
- https://docs.aws.amazon.com/sdkref/latest/guide/feature-static-credentials.html
- https://support.holmsecurity.com/knowledge/where-do-i-find-my-access-key-id-and-secret-access-key
- https://s3browser.com/aws-access-key-id-and-secret-access-key.aspx
- https://docs.aws.amazon.com/IAM/latest/UserGuide/security-creds.html
---

# aws-secret-key: AWS Secret Key

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Y2ppB4E8EIr4lYZHdRoblKjKBusBUlJoEUDy6eZI_B4Rqb8LMMP7boeM2dDN1bBYQYQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：AWS Secret Key
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: aws-secret-key

info:
  name: AWS Secret Key
  author: tess,Chemo850
  severity: unknown
  reference:
    - https://docs.aws.amazon.com/cli/latest/reference/sts/get-access-key-info.html
  metadata:
    verified: true
    max-request: 1
  tags: aws,exposure,tokens,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: regex
        part: body
        regex:
          - '\bAKIA[0-9A-Z]{16}\b'
          - '\b[A-Za-z0-9/+=]{40}\b'
        condition: and

    extractors:
      - type: regex
        part: body
        regex:
          - '\b[A-Za-z0-9/+=]{40}\b'
# digest: 4a0a0047304502205e58b7eabac9b862b4ffa81569b9d75c7d8f09ec2c8d988dbe93237264c922c2022100b8bcc731db24aede7a175614fbb0b5806dc0a3362d4fc9e2ae57fed3ffa2b22a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_aws-secret-key-aws-secret-key.yaml`](../../pocs/2025/2025_aws-secret-key-aws-secret-key.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/amazon/aws-secret-key.yaml
- https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html
- https://aws.amazon.com/blogs/security/wheres-my-secret-access-key/
- https://repost.aws/questions/QUERTTJQUyTR-ySqZ8dAKx5Q/how-do-i-see-the-access-key-secret-access-key
- https://aws.amazon.com/secrets-manager/
- https://docs.aws.amazon.com/secretsmanager/latest/userguide/create_secret.html
- https://k21academy.com/aws-cloud/create-access-and-secret-keys-in-aws/
- https://docs.aws.amazon.com/sdkref/latest/guide/feature-static-credentials.html
- https://support.holmsecurity.com/knowledge/where-do-i-find-my-access-key-id-and-secret-access-key
- https://s3browser.com/aws-access-key-id-and-secret-access-key.aspx
- https://docs.aws.amazon.com/IAM/latest/UserGuide/security-creds.html
