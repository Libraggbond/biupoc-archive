---
title: VMware vCenter (7.0.2.00100) provider-logo SSRF
cve: ''
severity: 中危
type: SSRF
vendor: vmware
product: VMware vCenter
published: '2021-12-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uvE4YfkIKAibXCzIvhNGmI1oIhAFAbgsvudQQhJWTym6Noh7D6cXC9N-IXhkvZtLh2kfZYV1mfo_ipFhjJWhTkFm5IZhnhk
references:
- https://www.ddpoc.com/DVB-2021-3096.html
---

# VMware vCenter (7.0.2.00100) provider-logo SSRF

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uvE4YfkIKAibXCzIvhNGmI1oIhAFAbgsvudQQhJWTym6Noh7D6cXC9N-IXhkvZtLh2kfZYV1mfo_ipFhjJWhTkFm5IZhnhk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SSRF
- **影响产品**：VMware vCenter
- **收录日期**：2021-12-07
- **PoC 状态**：Not yet public

## 描述

该漏洞源于h5-vcav-bootstrap-service组件的getProviderLogo函数中未对provider-logo参数做校验，直接拼接之后进行URL请求，导致漏洞的发生；攻击者通过构造特定的请求，可以访问vCenter Server服务器上的内部网络资源，并可以通过file协议访问任意文件，以及远程恶意页面加载。截止到通告发布，VMware vCenter 官方还未发布相关补丁，目前只披露7.0.2.00100,7.0.2.00000受该漏洞影响，其它受影响版本不详

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3096.html
