---
title: vBulletin 'subject' 参数跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: vbulletin
product: vBulletin
published: '2012-07-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/I7o7HmAXTZzfhwXGor04kuw553wFbn2z7YWvQ76M4UP3fsAPvzWFwJWFVxemU4Nr7SbnxAnztK4VdU9jBGCSzruW-rgGf7Y
references: []
---

# vBulletin 'subject' 参数跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/I7o7HmAXTZzfhwXGor04kuw553wFbn2z7YWvQ76M4UP3fsAPvzWFwJWFVxemU4Nr7SbnxAnztK4VdU9jBGCSzruW-rgGf7Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：vBulletin
- **收录日期**：2012-07-04
- **PoC 状态**：Not yet public

## 描述

vBulletin是美国Internet Brands和vBulletin Solutions公司共同开发的一款开源的商业Web论坛程序。 vBulletin中存在跨站脚本漏洞，该漏洞源于对用户提供的输入未经正确过滤。攻击者可利用该漏洞在受影响站点上下文的不知情用户浏览器上执行任意脚本代码，盗取基于cookie的认证证书进而发起其他攻击。vBulletin 4.1.12版本中存在该漏洞，其他版本也可能受到影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
