---
title: Mozilla Firefox/Thunderbird/SeaMonkey \'Array.reduceRight()\'整数溢出漏洞
cve: ''
severity: 严重
type: 整数溢出
vendor: ''
product: Mozilla Firefox Thunderbird SeaMonkey
published: '2011-07-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OEgGcQ7VpsJ8gjLbTB4orUvgPSak3Y9sMhYCwtKnFqsX_Z4US0TprxE_A_csv0GdyRYwALXhVhqE8V2kS84lnklScM9sYrc2NPSqMroK4ezofDhBQKyJhEg_AM8XExPZT2YSBRCD-Btq6w
references:
- https://stack.chaitin.com/vuldb/detail/81af12ec-c82e-4e97-b763-356fe1a04535
---

# Mozilla Firefox/Thunderbird/SeaMonkey \'Array.reduceRight()\'整数溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OEgGcQ7VpsJ8gjLbTB4orUvgPSak3Y9sMhYCwtKnFqsX_Z4US0TprxE_A_csv0GdyRYwALXhVhqE8V2kS84lnklScM9sYrc2NPSqMroK4ezofDhBQKyJhEg_AM8XExPZT2YSBRCD-Btq6w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：整数溢出
- **影响产品**：Mozilla Firefox Thunderbird SeaMonkey
- **收录日期**：2011-07-01
- **PoC 状态**：Not yet public

## 描述

Firefox是一款非常流行的开源WEB浏览器。Thunderbird是一个邮件客户端，支持IMAP、POP邮件协议以及HTML邮件格式。SeaMonkey是开源的Web浏览器、邮件和新闻组客户端、IRC会话客户端和HTML编辑器。Mozilla Firefox，Thunderbird和SeaMonkey的“Array.reduceRight()”函数中存在整数溢出漏洞。远程攻击者可借助超长JavaScript数组对象在易受攻击的应用程序上下文中执行任意代码，导致受影响的应用程序崩溃，并获取潜在敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/81af12ec-c82e-4e97-b763-356fe1a04535
