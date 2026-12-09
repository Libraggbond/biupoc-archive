---
title: WordPress 插件HTML5 视频播放器 < 2.5.27 存在SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: wordpress
product: WordPress
published: '2024-07-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_jZtFMCHxPIFJNha-1m0pdppf92QZNkuPeFLRDYoV0ajLr8lXYma4yJV2mp9bj6h1fwG3uIKup1speqNJtP7GnUAL0IqhjDxfzAvIWGrQIB17YCxac0UIsChjwH7z5s
references:
- https://www.ddpoc.com/DVB-2024-7425.html
---

# WordPress 插件HTML5 视频播放器 < 2.5.27 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_jZtFMCHxPIFJNha-1m0pdppf92QZNkuPeFLRDYoV0ajLr8lXYma4yJV2mp9bj6h1fwG3uIKup1speqNJtP7GnUAL0IqhjDxfzAvIWGrQIB17YCxac0UIsChjwH7z5s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：WordPress
- **收录日期**：2024-07-08
- **PoC 状态**：Not yet public

## 描述

HTML5 视频播放器 WordPress 插件2.5.27 之前的版本在 SQL 语句中使用参数之前不会从 REST路由中清理和转义参数，从而允许未经身份验证的用户执行 SQL 注入攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7425.html
