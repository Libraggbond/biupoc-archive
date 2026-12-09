---
title: 深科特 LEAN MES系统 WareHouseInOperation.ashx SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 深科特
product: 深科特LEAN MES系统
published: '2026-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mJ2NOKKNvbINzuIEfYmbZiXUm26a23HZKRgwFcDB4axuJcPuTXakHhMsjI6LsV0Ylz4N1eSQsal0jFQI7TRWxt0foJzPIHNOVB6SkVxDVwGgVG1_RaUG0pIpwkzL
references:
- https://www.ddpoc.com/DVB-2026-10951.html
- http://wiki.tidesec.com/docs/Weapon/Weapon-1h7mkd41gdcgb
- https://vip.mhtsec.com/category/ldxq/
- https://www.gm7.org/archives/46076
- https://bdziyi.com/category/ldxq/page/2/
---

# 深科特 LEAN MES系统 WareHouseInOperation.ashx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mJ2NOKKNvbINzuIEfYmbZiXUm26a23HZKRgwFcDB4axuJcPuTXakHhMsjI6LsV0Ylz4N1eSQsal0jFQI7TRWxt0foJzPIHNOVB6SkVxDVwGgVG1_RaUG0pIpwkzL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：深科特LEAN MES系统
- **收录日期**：2026-03-13
- **PoC 状态**：Not yet public

## 描述

深科特LEAN MES系统 WareHouseInOperation.ashx 接口存在SQL注入漏洞，未经身份验证的恶意攻击者利用 SQL注入漏洞获取数据库中的信息（例如管理员后台密码、站点用户个人信息）之外，攻击者甚至可以在高权限下向服务器写入命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-10951.html
- http://wiki.tidesec.com/docs/Weapon/Weapon-1h7mkd41gdcgb
- https://vip.mhtsec.com/category/ldxq/
- https://www.gm7.org/archives/46076
- https://bdziyi.com/category/ldxq/page/2/
