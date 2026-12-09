---
title: XMall商城listSearch存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: XMall
published: '2025-03-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YtZ5u13F-5c1F8iwwlLsKkrYji4xL5TDJiN8KiXmKkr7J7ydkXOMEUMTa0D2ZeV8Isa7tD6r91quzZdjTOdNHLIU_EkU
references:
- https://www.ddpoc.com/DVB-2024-6151.html
- https://avd.aliyun.com/detail?id=AVD-2024-24112
- https://cn-sec.com/archives/2507765.html
- https://cn-sec.com/archives/2508837.html
- https://ddpoc.com/DVB-2025-8924.html
- https://github.com/Exrick/xmall/issues/78
- https://cn-sec.com/archives/2507235.html
---

# XMall商城listSearch存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YtZ5u13F-5c1F8iwwlLsKkrYji4xL5TDJiN8KiXmKkr7J7ydkXOMEUMTa0D2ZeV8Isa7tD6r91quzZdjTOdNHLIU_EkU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：XMall
- **收录日期**：2025-03-04
- **PoC 状态**：Not yet public

## 描述

XMall 开源电商商城是开发者Exrick的一款基于SOA架构的分布式电商购物商城。XMall 商城存在SQL注入漏洞，未经身份验证的攻击者可以利用 SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6151.html
- https://avd.aliyun.com/detail?id=AVD-2024-24112
- https://cn-sec.com/archives/2507765.html
- https://cn-sec.com/archives/2508837.html
- https://ddpoc.com/DVB-2025-8924.html
- https://github.com/Exrick/xmall/issues/78
- https://cn-sec.com/archives/2507235.html
