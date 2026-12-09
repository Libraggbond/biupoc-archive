---
title: 竹云统一身份管理平台 hessian 反序列化漏洞
cve: ''
severity: 严重
type: 远程命令执行,反序列化漏洞
vendor: ''
product: 竹云统一身份管理平台
published: '2024-07-16'
poc: Public
language: http
source: https://www.ddpoc.com/DVB-2024-7501.html
biupoc_url: https://poc.biu.life/ti/mPyv4kJWwyEKOhXmUUCGx1Fa2U51mf6jsi_icU4vyDeZavKeq82JgrD_ww3CsjV89HydK8KYIgMLio793Z6U_GaE9Gx-qIe0tzcLjHr5CmhPwFNd
references:
- https://www.ddpoc.com/DVB-2024-7501.html
---

# 竹云统一身份管理平台 hessian 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mPyv4kJWwyEKOhXmUUCGx1Fa2U51mf6jsi_icU4vyDeZavKeq82JgrD_ww3CsjV89HydK8KYIgMLio793Z6U_GaE9Gx-qIe0tzcLjHr5CmhPwFNd) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行,反序列化漏洞
- **影响产品**：竹云统一身份管理平台
- **收录日期**：2024-07-16
- **PoC 状态**：Public

## 描述

竹云统一身份管理平台 BIM 是深圳竹云科技股份有限公司旗下一款用户身份信息统一管理平台，竹云统一身份管理平台 BIM存在不安全的反序列化，攻击者可通过构造恶意请求，反序列化任意类并传入恶意参数，造成hessian反序列化，在目标服务器上执行恶意类，从而控制服务器。

## PoC

```http
POST /bim-server/remote/hessian/CommonService HTTP/1.1
Host: 
Content-Type: application/x-hessian
```

独立文件：[`pocs/2024/2024_竹云统一身份管理平台-hessian-反序列化漏洞.http`](../../pocs/2024/2024_竹云统一身份管理平台-hessian-反序列化漏洞.http)


## 参考链接

- https://www.ddpoc.com/DVB-2024-7501.html
