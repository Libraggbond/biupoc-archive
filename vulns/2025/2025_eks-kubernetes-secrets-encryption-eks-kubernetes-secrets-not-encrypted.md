---
title: 'eks-kubernetes-secrets-encryption: EKS Kubernetes Secrets not Encrypted'
cve: ''
severity: 高危
type: ''
vendor: ''
product: eks kubernetes secrets encryption
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-kubernetes-secrets-encryption.yaml
biupoc_url: https://poc.biu.life/ti/NHSEntFjikZXIoPp5ciwCIuclNjQdczD8trBHtIbWGmDjZUDaDpEcYZp2xGsCCqjWCdkVsPTeAEEnJG_EuUI3CvQgpdtMcUIdjZ27g7WIw8
references:
- https://docs.aws.amazon.com/eks/latest/userguide/enable-kms.html
- https://stackoverflow.com/questions/74188610/are-eks-secrets-encrypted-by-default
- https://docs.aws.amazon.com/eks/latest/best-practices/data-encryption-and-secrets-management.html
- https://cloud-kb.sentinelone.com/eks-secrets-not-encrypted
- https://blog.ascendingdc.com/eks-best-practice-store-secrets-for-sensitive-data/
- https://pages.awscloud.com/rs/112-TZM-766/images/2020_0502-CON_Slide-Deck.pdf
- https://github.com/eksctl-io/eksctl/issues/4504
- https://kubedemy.io/aws-eks-part-16-enable-secrets-encryption-at-rest-with-aws-kms-service
- https://oneuptime.com/blog/post/2026-03-20-eks-secrets-encryption-opentofu/view
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.1
---

# eks-kubernetes-secrets-encryption: EKS Kubernetes Secrets not Encrypted

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NHSEntFjikZXIoPp5ciwCIuclNjQdczD8trBHtIbWGmDjZUDaDpEcYZp2xGsCCqjWCdkVsPTeAEEnJG_EuUI3CvQgpdtMcUIdjZ27g7WIw8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：eks kubernetes secrets encryption
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon Elastic Kubernetes Service (EKS) clusters have encryption enabled for Kubernetes secrets using AWS KMS Customer Master Keys (CMKs). This is a security best practice for protecting sensitive data stored in Kubernetes secrets.

## PoC

```yaml
id: eks-kubernetes-secrets-encryption

info:
  name: EKS Kubernetes Secrets not Encrypted
  author: princechaddha
  severity: high
  description: |
    Ensure that your Amazon Elastic Kubernetes Service (EKS) clusters have encryption enabled for Kubernetes secrets using AWS KMS Customer Master Keys (CMKs). This is a security best practice for protecting sensitive data stored in Kubernetes secrets.
  impact: |
    Without encryption enabled, Kubernetes secrets are stored in plaintext, making them vulnerable to unauthorized access and potentially violating compliance requirements for data-at-rest encryption.
  remediation: |
    Enable encryption for your EKS cluster by creating a KMS CMK and configuring it for the cluster. Note that this requires recreating the cluster with the encryption configuration.
  reference:
    - https://docs.aws.amazon.com/eks/latest/userguide/encryption-configuration.html
    - https://docs.aws.amazon.com/eks/latest/userguide/update-cluster.html
  tags: cloud,devops,aws,amazon,eks,aws-cloud-config

variables:
  region: "us-east-1"

flow: |
  code(1)
  for(let cluster of iterate(template.clusters)){
    set("cluster", cluster)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aws eks list-clusters --region $region --query 'clusters' --output json

    extractors:
      - type: json
        name: clusters
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      aws eks describe-cluster --region $region --name $cluster --query 'cluster.encryptionConfig[*].provider.keyArn' --output json

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"EKS cluster " + cluster + " does not have encryption enabled for Kubernetes secrets"'
# digest: 4b0a0048304602210095384f513dd7c3cfcf985e2bb4c95fd1ef48deb4c6d60d5e2068f5be999999a7022100dc5163ca0d48f98dd9991cfb47bfa72632a09376f17fb74868870b8816f9e944:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_eks-kubernetes-secrets-encryption-eks-kubernetes-secrets-not-encrypted.yaml`](../../pocs/2025/2025_eks-kubernetes-secrets-encryption-eks-kubernetes-secrets-not-encrypted.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-kubernetes-secrets-encryption.yaml
- https://docs.aws.amazon.com/eks/latest/userguide/enable-kms.html
- https://stackoverflow.com/questions/74188610/are-eks-secrets-encrypted-by-default
- https://docs.aws.amazon.com/eks/latest/best-practices/data-encryption-and-secrets-management.html
- https://cloud-kb.sentinelone.com/eks-secrets-not-encrypted
- https://blog.ascendingdc.com/eks-best-practice-store-secrets-for-sensitive-data/
- https://pages.awscloud.com/rs/112-TZM-766/images/2020_0502-CON_Slide-Deck.pdf
- https://github.com/eksctl-io/eksctl/issues/4504
- https://kubedemy.io/aws-eks-part-16-enable-secrets-encryption-at-rest-with-aws-kms-service
- https://oneuptime.com/blog/post/2026-03-20-eks-secrets-encryption-opentofu/view
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.1
