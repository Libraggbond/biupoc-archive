---
title: 'minio-browser: MinIO Browser'
cve: ''
severity: 低危
type: ''
vendor: minio
product: minio browser
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/minio-browser.yaml
biupoc_url: https://poc.biu.life/ti/OqnhCVeZShQeAB7zq9CoD85iijJVQsrmnDjWrrI5MggsKONFN3giIBffI3ZKVKI
references:
- https://www.min.io/
- https://github.com/minio/minio
- https://github.com/OpenMaxIO/openmaxio-object-browser
- https://github.com/minio/object-browser
- https://hub.docker.com/r/minio/minio
- https://play.min.io/
- https://docs.min.io/
- https://www.min.io/download
---

# minio-browser: MinIO Browser

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OqnhCVeZShQeAB7zq9CoD85iijJVQsrmnDjWrrI5MggsKONFN3giIBffI3ZKVKI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：minio browser
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

MinIO Browser is a web-based interface for MinIO server.shodan: title:"MinIO Browser"

## PoC

```yaml
id: minio-browser

info:
  name: MinIO Browser
  author: pikpikcu
  severity: info
  verified: true
  description: |-
    MinIO Browser is a web-based interface for MinIO server.
    shodan: title:"MinIO Browser"
  tags: panel,minio,detect
  created: 2024/01/05

rules:
  r0:
    request:
      method: GET
      path: /minio/login
    expression: response.status == 200 && response.body.ibcontains(b'<title>minio browser</title>')
expression: r0()
```

独立文件：[`pocs/2025/2025_minio-browser-minio-browser.yaml`](../../pocs/2025/2025_minio-browser-minio-browser.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/minio-browser.yaml
- https://www.min.io/
- https://github.com/minio/minio
- https://github.com/OpenMaxIO/openmaxio-object-browser
- https://github.com/minio/object-browser
- https://hub.docker.com/r/minio/minio
- https://play.min.io/
- https://docs.min.io/
- https://www.min.io/download
