---
title: aoyanfei/redis-admin redis客户端默认口令
cve: ''
severity: 高危
type: 弱口令
vendor: redis
product: Redis
published: '2024-02-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z42wa978-5n92LBly-U1eFKBPi082UHPD3qxSxpMCHUrbQ97janFUO8WkgPs-8KDmhQ0WpvVu4hPFJVVn8Z7ey_zf8xxlw
references:
- https://www.ddpoc.com/DVB-2024-6316.html
---

# aoyanfei/redis-admin redis客户端默认口令

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z42wa978-5n92LBly-U1eFKBPi082UHPD3qxSxpMCHUrbQ97janFUO8WkgPs-8KDmhQ0WpvVu4hPFJVVn8Z7ey_zf8xxlw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：Redis
- **收录日期**：2024-02-29
- **PoC 状态**：Not yet public

## 描述

aoyanfei/redis-admin是一个用docker快速启动的轻量级Redis缓存图形化管理工具，该系统存在默认口令，攻击者可以直接登录管理redis数据

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6316.html
