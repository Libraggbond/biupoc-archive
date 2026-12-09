---
title: 金华迪加现场大屏互动系统vote存在SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 迪加现场大屏互动系统
published: '2025-03-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/k3lYZLU6naLzmHxa9HCgrMw22G4RGxeLBW2fsjTEpNLvveL3Wvt12ElbzJP2RoNxZKsFxQOq6BtGanMqoCanJ3z81xXs-RI_XK58F0ag5hoxcQ
references:
- https://ddpoc.com/DVB-2025-9018.html
- https://cn-sec.com/archives/tag/%E9%87%91%E5%8D%8E%E8%BF%AA%E5%8A%A0%E7%8E%B0%E5%9C%BA%E5%A4%A7%E5%B1%8F%E4%BA%92%E5%8A%A8%E7%B3%BB%E7%BB%9F
- https://cn-sec.com/archives/3933087.html
- https://www.tutusec.com/author/3/page/8?orderby=post__in&tab=post&status=moderator
- https://bdziyi.com/58467/
- https://cn-sec.com/archives/4419198.html
- https://ddpoc.com/DVB-2025-9167.html
- https://www.gm7.org/archives/32778
---

# 金华迪加现场大屏互动系统vote存在SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/k3lYZLU6naLzmHxa9HCgrMw22G4RGxeLBW2fsjTEpNLvveL3Wvt12ElbzJP2RoNxZKsFxQOq6BtGanMqoCanJ3z81xXs-RI_XK58F0ag5hoxcQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：迪加现场大屏互动系统
- **收录日期**：2025-03-28
- **PoC 状态**：Not yet public

## 描述

金华迪加网络科技有限公司是一家民营企业，专注于开发和优化现场互动系统平台,其主要产品是现场活动大屏幕系统。这个系统被设计用于增强活动现场的互动性，提供技术支持给合作企业。金华迪加网络科技有限公司现场大屏互动系统vote接口存在sql注入漏洞，未经身份验证的攻击者通过漏sql注入获取敏感信息，或进一步获取系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-9018.html
- https://cn-sec.com/archives/tag/%E9%87%91%E5%8D%8E%E8%BF%AA%E5%8A%A0%E7%8E%B0%E5%9C%BA%E5%A4%A7%E5%B1%8F%E4%BA%92%E5%8A%A8%E7%B3%BB%E7%BB%9F
- https://cn-sec.com/archives/3933087.html
- https://www.tutusec.com/author/3/page/8?orderby=post__in&tab=post&status=moderator
- https://bdziyi.com/58467/
- https://cn-sec.com/archives/4419198.html
- https://ddpoc.com/DVB-2025-9167.html
- https://www.gm7.org/archives/32778
