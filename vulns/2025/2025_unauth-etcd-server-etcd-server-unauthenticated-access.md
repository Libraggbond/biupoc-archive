---
title: 'unauth-etcd-server: Etcd Server - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Etcd Server
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/kubernetes/unauth-etcd-server.yaml
biupoc_url: https://poc.biu.life/ti/Hh_-zzHckxDgbei4tj9t8__V4snueCLdX3sEAhxrYYvJ2FDfmeiYh3lgh7fK-nKFbD2kbHVMBBUgZcRtAxKereYzv4gxEM7h
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.4.2
- https://s4e.io/tools/etcd-server-unauthenticated-access-scanner
- https://www.rapid7.com/db/vulnerabilities/http-etcd-unauthenticated-api-data-leak/
- https://hackviser.com/tactics/pentesting/services/etcd
- https://nvd.nist.gov/vuln/detail/CVE-2026-33413
- https://github.com/etcd-io/etcd/security/advisories/GHSA-q8m4-xhhv-38mg
- https://etcd.io/blog/2026/mar20-patch-release/
- https://www.cryptika.com/critical-etcd-auth-bypass-flaw-allows-unauthorized-access-to-sensitive-cluster-apis/
---

# unauth-etcd-server: Etcd Server - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Hh_-zzHckxDgbei4tj9t8__V4snueCLdX3sEAhxrYYvJ2FDfmeiYh3lgh7fK-nKFbD2kbHVMBBUgZcRtAxKereYzv4gxEM7h) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Etcd Server
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

A Kubernetes etcd server stores the cluster secrets and configurations files. Anonymous access on etcd allows unauthenticated access the data without providing any authentication credentials.

## PoC

```yaml
id: unauth-etcd-server

info:
  name: Etcd Server - Unauthenticated Access
  author: sharath,pussycat0x
  severity: high
  description: |
    A Kubernetes etcd server stores the cluster secrets and configurations files. Anonymous access on etcd allows unauthenticated access the data without providing any authentication credentials.
  remediation: https://etcd.io/docs/v2.3/authentication
  reference:
    - https://www.optiv.com/insights/source-zero/blog/kubernetes-attack-surface
  metadata:
    verified: true
    max-request: 1
    shodan-query: product:"etcd"
  tags: tech,k8s,kubernetes,devops,etcd,unauth,anonymous,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/v2/keys/"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"node":'
          - '"key":'
        condition: and

      - type: word
        part: header
        words:
          - "application/json"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502210089febf51eb643d7c6e7ebb4996b13c8356cafad2af6317838c61d818732fe1680220340e1272fa9785ac2807ce0c4b3bf91434f2712df0d398773ffa98c15c9097e6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-etcd-server-etcd-server-unauthenticated-access.yaml`](../../pocs/2025/2025_unauth-etcd-server-etcd-server-unauthenticated-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/kubernetes/unauth-etcd-server.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.4.2
- https://s4e.io/tools/etcd-server-unauthenticated-access-scanner
- https://www.rapid7.com/db/vulnerabilities/http-etcd-unauthenticated-api-data-leak/
- https://hackviser.com/tactics/pentesting/services/etcd
- https://nvd.nist.gov/vuln/detail/CVE-2026-33413
- https://github.com/etcd-io/etcd/security/advisories/GHSA-q8m4-xhhv-38mg
- https://etcd.io/blog/2026/mar20-patch-release/
- https://www.cryptika.com/critical-etcd-auth-bypass-flaw-allows-unauthorized-access-to-sensitive-cluster-apis/
