---
title: 'kubernetes-etcd-keys: Kubernetes etcd Keys - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Kubernetes etcd
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/kubernetes-etcd-keys.yaml
biupoc_url: https://poc.biu.life/ti/mHuCajjyKiEB7ZQ4SapByrnIl1mTv-mrQVb0Jj8Ms0mM3-tKnnRfwHobzLqiUjPN00HPSCKhrv2_xNn16LsnL7II
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/kubernetes-etcd-keys.yaml
- https://s4e.io/tools/kubernetes-etcd-keys-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/commits?after=03c2ef23918126b24acb6ff78a6d8b9482e2af07+34
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.2
- https://www.securityscientist.net/blog/12-questions-and-answers-about-etcd-exposure/
- https://www.rbtsec.com/blog/kubernetes-pentesting-part-five-full-etcd-secrets-dump/
- https://www.startupdefense.io/cyberattacks/kubernetes-etcd-exploitation
---

# kubernetes-etcd-keys: Kubernetes etcd Keys - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mHuCajjyKiEB7ZQ4SapByrnIl1mTv-mrQVb0Jj8Ms0mM3-tKnnRfwHobzLqiUjPN00HPSCKhrv2_xNn16LsnL7II) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Kubernetes etcd
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Kubernetes private etcd keys are exposed.

## PoC

```yaml
id: kubernetes-etcd-keys

info:
  name: Kubernetes etcd Keys - Exposure
  author: Hardik-Solanki
  severity: medium
  description: Kubernetes private etcd keys are exposed.
  reference:
    - https://github.com/maurosoria/dirsearch/blob/master/db/dicc.txt
  metadata:
    verified: true
    max-request: 1
    github-query: filename:apiserver-etcd-client.key
  tags: files,exposure,kubernetes,k8s,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/apiserver-etcd-client.key"

    matchers-condition: and
    matchers:
      - type: regex
        part: body
        regex:
          - '(?m)^-----BEGIN PRIVATE KEY-----'

      - type: word
        part: header
        words:
          - "application/json"
          - "application/html"
        condition: and
        negative: true

      - type: status
        status:
          - 200
# digest: 4b0a004830460221009e4d081b714a46bfdf0e333e20aa857ea5bc99d73043f83cc89a42caa126d8ee0221008bedb2f946f9d39381a7fed5d4408d92d09824fa6d3b62e14e73e66ac808c923:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_kubernetes-etcd-keys-kubernetes-etcd-keys-exposure.yaml`](../../pocs/2025/2025_kubernetes-etcd-keys-kubernetes-etcd-keys-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/kubernetes-etcd-keys.yaml
- https://s4e.io/tools/kubernetes-etcd-keys-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/commits?after=03c2ef23918126b24acb6ff78a6d8b9482e2af07+34
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.2
- https://www.securityscientist.net/blog/12-questions-and-answers-about-etcd-exposure/
- https://www.rbtsec.com/blog/kubernetes-pentesting-part-five-full-etcd-secrets-dump/
- https://www.startupdefense.io/cyberattacks/kubernetes-etcd-exploitation
