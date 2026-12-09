---
title: 深信服运维安全管理系统 getLdap 代码执行漏洞
cve: ''
severity: 高危
type: 命令注入
vendor: 深信服
product: 深信服运维安全管理系统
published: '2026-03-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WSYRJe2MnNytcfDYsQ8oDMP6YH0NEKbpsssqMgHEAGLqo8hrdeWF1J2c08aC6aPIUZSWWXqSyffMpI22F9062jspE2fbXuwS7Rbc4EygOErLbrXgIoIW
references:
- https://mrxn.net/jswz/sangfor_osm-getLdap-rce.html
- https://www.ddpoc.com/DVB-2026-11011.html
- https://www.sangfor.com.cn/sec_center/details/5802e177c6a84e1eb7389809936a13fc
- https://www.sentinelone.com/vulnerability-database/cve-2025-15503/
- https://cve.imfht.com/detail/CVE-2026-1414?lang=en
- https://github.com/master-abc/cve/issues/14
- https://www.sangfor.com.cn/sec_center/bulletins
---

# 深信服运维安全管理系统 getLdap 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WSYRJe2MnNytcfDYsQ8oDMP6YH0NEKbpsssqMgHEAGLqo8hrdeWF1J2c08aC6aPIUZSWWXqSyffMpI22F9062jspE2fbXuwS7Rbc4EygOErLbrXgIoIW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令注入
- **影响产品**：深信服运维安全管理系统
- **收录日期**：2026-03-24
- **PoC 状态**：Not yet public

## 描述

该漏洞是运维安全管理系统 getLdap接口存在远程命令执行漏洞，攻击者可通过构造恶意请求，在目标服务器上执行任意命令，导致服务器被控制和敏感数据泄露，危害极大。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/sangfor_osm-getLdap-rce.html
- https://www.ddpoc.com/DVB-2026-11011.html
- https://www.sangfor.com.cn/sec_center/details/5802e177c6a84e1eb7389809936a13fc
- https://www.sentinelone.com/vulnerability-database/cve-2025-15503/
- https://cve.imfht.com/detail/CVE-2026-1414?lang=en
- https://github.com/master-abc/cve/issues/14
- https://www.sangfor.com.cn/sec_center/bulletins
