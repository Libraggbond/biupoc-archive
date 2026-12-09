---
title: Proxmox VE身份认证绕过漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: ''
product: ''
published: '2026-09-03 16:28:52'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/p-DkceBH_CG8XZLFGT1wgXZYZDPPaXDfiXv-OftdoJo1rpbvsOBY12F5DUlzjybkgMpX6jAk_Cb7K4SjAw
references:
- https://stack.chaitin.com/vuldb/detail/7a5ace07-85aa-4720-967b-8db1e476c281
---

# Proxmox VE身份认证绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/p-DkceBH_CG8XZLFGT1wgXZYZDPPaXDfiXv-OftdoJo1rpbvsOBY12F5DUlzjybkgMpX6jAk_Cb7K4SjAw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **收录日期**：2026-09-03 16:28:52
- **PoC 状态**：Not yet public

## 描述

Proxmox VE 的 libpve-access-control 组件存在身份认证绕过漏洞。攻击者向 API 登录接口提交特制的 tfa-challenge 参数，可绕过密码验证，直接以未启用双因素认证（2FA）的现有用户身份登录，默认影响高权限的 root@pam 账户。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/7a5ace07-85aa-4720-967b-8db1e476c281
