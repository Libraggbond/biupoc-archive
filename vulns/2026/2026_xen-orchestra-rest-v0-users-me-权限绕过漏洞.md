---
title: Xen Orchestra /rest/v0/users/me 权限绕过漏洞
cve: ''
severity: 高危
type: 权限绕过
vendor: ''
product: ''
published: '2026-11-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jnaVbEtiY8GilHrJT-EvTtDma_31DqoxYgxLu0Ct519bpllXBgVCgqlnah7i81vE84xH2PzGf54azkBBVITq1X9b1PT07psSR2g
references:
- https://gobysec.net/updates#
---

# Xen Orchestra /rest/v0/users/me 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jnaVbEtiY8GilHrJT-EvTtDma_31DqoxYgxLu0Ct519bpllXBgVCgqlnah7i81vE84xH2PzGf54azkBBVITq1X9b1PT07psSR2g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：权限绕过
- **收录日期**：2026-11-20
- **PoC 状态**：Not yet public

## 描述

Xen Orchestra 是 XCP-ng 与 XenServer 的 Web 管理平台，通过 REST API 管理虚拟机、存储与宿主机。其 REST 层对 Cookie 中的 authenticationToken 值做反序列化时，j:%7B%7D 会被解析为空对象，令牌查询退化为无过滤条件并返回首个令牌，未认证攻击者仅需一个 Cookie 即以该令牌所有者身份访问管理接口。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
