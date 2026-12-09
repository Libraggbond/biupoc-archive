---
title: 通天星CMSV6车载定位监控平台 downloadLogger.action SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 通天星CMSV6车载定位监控平台
published: '2024-03-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vncTv1rLTvW80eZhMZDOtwem15YzTGJyw0zAiEymfmE8PRZr13oUX6jDFYgHwnFqitayy8bFq3lX8h7q8bAyzPGKPf3uC1P68wLyPNRrvTC_6XpZN4R16E4sKiBQW0Aj4Qlrb8-8Rg
references:
- https://www.ddpoc.com/DVB-2024-6434.html
---

# 通天星CMSV6车载定位监控平台 downloadLogger.action SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vncTv1rLTvW80eZhMZDOtwem15YzTGJyw0zAiEymfmE8PRZr13oUX6jDFYgHwnFqitayy8bFq3lX8h7q8bAyzPGKPf3uC1P68wLyPNRrvTC_6XpZN4R16E4sKiBQW0Aj4Qlrb8-8Rg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：通天星CMSV6车载定位监控平台
- **收录日期**：2024-03-15
- **PoC 状态**：Not yet public

## 描述

通天星CMSV6车载视频监控平台 downloadLogger.action接口处存在SQL注入漏洞，未经身份认证的攻击者可以通过此漏洞获取数据库敏感信息，深入利用可获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6434.html
