---
title: MapProxy /demo 文件包含漏洞
cve: ''
severity: 高危
type: 文件包含
vendor: mapproxy
product: MapProxy
published: '2025-08-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Cyv5jCwvoWZ2fIoZomRUTSHxlYdtmz_oXZgDaOuitf9wvyN5B6BCcfn6rT8_wEMQ5VXIWxEvUISqKg
references:
- https://github.com/mapproxy/mapproxy/issues/526
- https://security.snyk.io/package/pip/MapProxy/1.13.0
- https://security.snyk.io/package/pip/mapproxy/1.15.0
---

# MapProxy /demo 文件包含漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Cyv5jCwvoWZ2fIoZomRUTSHxlYdtmz_oXZgDaOuitf9wvyN5B6BCcfn6rT8_wEMQ5VXIWxEvUISqKg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件包含
- **影响产品**：MapProxy
- **收录日期**：2025-08-29
- **PoC 状态**：Not yet public

## 描述

MapProxy 是一个开源的地图代理服务，通常用于缓存和加速地图服务的访问。该漏洞存在于 MapProxy 的 /demo 接口中，攻击者可以通过特制的请求读取服务器上的任意文件，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/mapproxy/mapproxy/issues/526
- https://security.snyk.io/package/pip/MapProxy/1.13.0
- https://security.snyk.io/package/pip/mapproxy/1.15.0
