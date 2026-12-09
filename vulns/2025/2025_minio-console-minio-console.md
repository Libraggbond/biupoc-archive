---
title: 'minio-console: MinIO Console'
cve: ''
severity: 低危
type: ''
vendor: minio
product: MinIO Console
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/minio-console.yaml
biupoc_url: https://poc.biu.life/ti/ntIcTceNfN4SLz4yH2XFhYBlqu_dsBZsEFB1rixHuTAW24LxPa9bJ2k9JTqAong
references:
- https://github.com/minio/console
- https://docs.min.io/
- https://minio-docs.tf.fo/administration/minio-console
- https://docs.min.io/aistor/administration/console/
- https://www.min.io/
- https://github.com/CESNET/minio-console
- https://github.com/opens3/console
- https://github.com/huncrys/minio-console
- https://charts.min.io/
- https://hub.docker.com/r/minio/minio
---

# minio-console: MinIO Console

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ntIcTceNfN4SLz4yH2XFhYBlqu_dsBZsEFB1rixHuTAW24LxPa9bJ2k9JTqAong) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：MinIO Console
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

MinIO Console is a web-based interface for MinIO server.fofa: app="MinIO-Console"shodan: title:"MinIO Console"

## PoC

```yaml
id: minio-console

info:
  name: MinIO Console
  author: pussycat0x
  severity: info
  verified: true
  description: |-
    MinIO Console is a web-based interface for MinIO server.
    fofa: app="MinIO-Console"
    shodan: title:"MinIO Console"
  tags: panel,minio,detect
  created: 2024/01/05

rules:
  r0:
    request:
      method: GET
      path: /login
      follow_redirects: true
    expression: response.status == 200 && response.body.ibcontains(b'<title>minio console</title>')
expression: r0()
```

独立文件：[`pocs/2025/2025_minio-console-minio-console.yaml`](../../pocs/2025/2025_minio-console-minio-console.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/minio-console.yaml
- https://github.com/minio/console
- https://docs.min.io/
- https://minio-docs.tf.fo/administration/minio-console
- https://docs.min.io/aistor/administration/console/
- https://www.min.io/
- https://github.com/CESNET/minio-console
- https://github.com/opens3/console
- https://github.com/huncrys/minio-console
- https://charts.min.io/
- https://hub.docker.com/r/minio/minio
