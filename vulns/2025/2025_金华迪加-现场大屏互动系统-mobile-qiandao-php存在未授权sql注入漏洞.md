---
title: 金华迪加 现场大屏互动系统/mobile/qiandao.php存在未授权SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 迪加现场大屏互动系统
published: '2025-05-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1U4sVq4MrY3hclUod3YVv1__KVxgPEyKyoAgxXEh_romRbIWSQ3lDMEEI_KHymYzF3l_TZDUZqNePAUK55dwg79CSJb69dPmKVa_rzdW7llyLL_D3kBHUfSZQPkIGdK8QC4WPAI3s1j1idfNixlCJI0
references:
- https://ddpoc.com/DVB-2025-9167.html
- https://cn-sec.com/archives/4419198.html
- https://ddpoc.com/DVB-2025-9770.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://cn-sec.com/archives/tag/qiandao
---

# 金华迪加 现场大屏互动系统/mobile/qiandao.php存在未授权SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1U4sVq4MrY3hclUod3YVv1__KVxgPEyKyoAgxXEh_romRbIWSQ3lDMEEI_KHymYzF3l_TZDUZqNePAUK55dwg79CSJb69dPmKVa_rzdW7llyLL_D3kBHUfSZQPkIGdK8QC4WPAI3s1j1idfNixlCJI0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：迪加现场大屏互动系统
- **收录日期**：2025-05-16
- **PoC 状态**：Not yet public

## 描述

金华迪加现场大屏互动系统的/mobile/qiandao.php 接口存在SQL注入漏洞，攻击者可通过构造恶意请求参数（如音乐路径或ID）注入非法SQL指令，可能导致数据库信息泄露、数据篡改或服务端权限沦陷。该漏洞源于未对用户输入进行严格过滤或参数化查询，属于典型的后端安全缺陷，需紧急修补以避免业务风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-9167.html
- https://cn-sec.com/archives/4419198.html
- https://ddpoc.com/DVB-2025-9770.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://cn-sec.com/archives/tag/qiandao
