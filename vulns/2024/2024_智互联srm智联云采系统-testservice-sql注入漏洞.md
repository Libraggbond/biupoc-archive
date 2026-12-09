---
title: 智互联SRM智联云采系统 testService SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 智互联SRM智联云采系统
published: '2024-10-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UdQJuwGgiYub3UXbpkHINg--G-2egFZU2oViVB7aU49eQneqH08XVOFrirvRq94e7vX27EenRm5ri4uY1f5X9CSHWreMo5PDCS7O9QrgwvCBcq9TzA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%99%BA%E4%BA%92%E8%81%94%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/%E6%99%BA%E8%81%94%E4%BA%91%E9%87%87testService%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/user_hs/article/details/143063377
- https://cn-sec.com/archives/3355531.html
- https://www.yingjikeji.cn/sys-nd/604.html
- https://cn-sec.com/archives/3289295.html
- https://www.secevery.com/toBugInfo?id=1859196222999150593
- https://gitea.com/Run0nceEx/POC
- https://ddpoc.com/DVB-2024-8481.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 智互联SRM智联云采系统 testService SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UdQJuwGgiYub3UXbpkHINg--G-2egFZU2oViVB7aU49eQneqH08XVOFrirvRq94e7vX27EenRm5ri4uY1f5X9CSHWreMo5PDCS7O9QrgwvCBcq9TzA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：智互联SRM智联云采系统
- **收录日期**：2024-10-12
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%99%BA%E4%BA%92%E8%81%94%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/%E6%99%BA%E8%81%94%E4%BA%91%E9%87%87testService%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/user_hs/article/details/143063377
- https://cn-sec.com/archives/3355531.html
- https://www.yingjikeji.cn/sys-nd/604.html
- https://cn-sec.com/archives/3289295.html
- https://www.secevery.com/toBugInfo?id=1859196222999150593
- https://gitea.com/Run0nceEx/POC
- https://ddpoc.com/DVB-2024-8481.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
