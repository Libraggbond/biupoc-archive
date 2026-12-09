---
title: Kuboard默认口令
cve: ''
severity: 高危
type: 弱口令
vendor: kuboard
product: Kuboard
published: '2024-02-28'
poc: Public
language: http
source: https://www.ddpoc.com/DVB-2024-6303.html
biupoc_url: https://poc.biu.life/ti/30gaCSsf0t3obzOML2sl1Uxg_4nzWN0TFGOBRPtv4LvENd9-VJ7XHKZiI4c
references:
- https://www.ddpoc.com/DVB-2024-6303.html
---

# Kuboard默认口令

> 数据来源：[BiuPoC](https://poc.biu.life/ti/30gaCSsf0t3obzOML2sl1Uxg_4nzWN0TFGOBRPtv4LvENd9-VJ7XHKZiI4c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：Kuboard
- **收录日期**：2024-02-28
- **PoC 状态**：Public

## 描述

Kuboard，是一款免费的 Kubernetes 图形化管理工具，Kuboard 力图帮助用户快速在 Kubernetes上落地微服务。Kuboard存在默认口令可以通过默认口令登录Kuboard，管理Kubernetes。

## PoC

```http
## Kuboard默认口令

漏洞描述：

Kuboard，是一款免费的 Kubernetes 图形化管理工具，Kuboard 力图帮助用户快速在 Kubernetes 上落地微服务。Kuboard存在默认口令可以通过默认口令登录Kuboard，管理Kubernetes。

admin/kuboard123
```

独立文件：[`pocs/2024/2024_kuboard默认口令.http`](../../pocs/2024/2024_kuboard默认口令.http)


## 参考链接

- https://www.ddpoc.com/DVB-2024-6303.html
