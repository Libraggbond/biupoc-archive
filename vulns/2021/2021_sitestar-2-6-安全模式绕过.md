---
title: SiteStar 2.6-安全模式绕过
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: ''
product: SiteStar 2.6
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/J_aECx_DKcqiHJChsQ3lRdttodZB0Lf4gFbcHfHwxlxinR7EkcsOKbSuzeJl_AQtRxd10QOqWkE
references:
- https://www.ddpoc.com/DVB-2021-1462.html
---

# SiteStar 2.6-安全模式绕过

> 数据来源：[BiuPoC](https://poc.biu.life/ti/J_aECx_DKcqiHJChsQ3lRdttodZB0Lf4gFbcHfHwxlxinR7EkcsOKbSuzeJl_AQtRxd10QOqWkE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：SiteStar 2.6
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】SiteStar 【涉及版本】v2.6 【漏洞描述】 SiteStar 2.6文件install/lload.php语句中逻辑存在漏洞，我们只要把$_a变量赋值check，就能够跳过exit语句，继续重新安装网站程序。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1462.html
