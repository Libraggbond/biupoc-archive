---
title: DragonByte vBSecurity for vBulletin 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: vbulletin
product: vBulletin
published: '2018-06-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YFW3PT67KP_AAcaIiRBs9JEF85VaSG2YdRUTobUMw-PG03tuoJZlD6qOe7r_ks1z3NGT3BNNnCGQGQg-N29gC27bZ0YIUuRbAbDbktxc
references: []
---

# DragonByte vBSecurity for vBulletin 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YFW3PT67KP_AAcaIiRBs9JEF85VaSG2YdRUTobUMw-PG03tuoJZlD6qOe7r_ks1z3NGT3BNNnCGQGQg-N29gC27bZ0YIUuRbAbDbktxc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：vBulletin
- **收录日期**：2018-06-20
- **PoC 状态**：Not yet public

## 描述

DragonByte vBSecurity for vBulletin是苏格兰DragonByte Technologies公司的一套基于vBulletin的适用于网站的安全防护软件。该软件能够监控配置文件修改、用户登录，并在网站安全受到威胁时发出警报。 DragonByte vBSecurity for vBulletin 3.3.0之前的3.x版本中的library/DBTech/Security/Action/Sessions.php文件存在跨站脚本漏洞。攻击者可借助Login Sessions功能中的$session['user_agent']利用该漏洞注入任意web脚本或HTML。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
