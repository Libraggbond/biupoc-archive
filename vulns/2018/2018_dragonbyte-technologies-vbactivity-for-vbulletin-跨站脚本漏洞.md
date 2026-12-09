---
title: DragonByte Technologies vbActivity for vBulletin 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: vbulletin
product: vBulletin
published: '2018-01-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/__BRQVHUabUcWJyREez-IQBojkqp0WYM9iRCYZGEtStR8QgLjuxWP16ehzL6qFOqDi25sOf-oHoe0eEim4Y-WOMVfRDwugKM_GTaoHlTi5B0pLjqWaLPVXfmeynYVQ
references: []
---

# DragonByte Technologies vbActivity for vBulletin 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/__BRQVHUabUcWJyREez-IQBojkqp0WYM9iRCYZGEtStR8QgLjuxWP16ehzL6qFOqDi25sOf-oHoe0eEim4Y-WOMVfRDwugKM_GTaoHlTi5B0pLjqWaLPVXfmeynYVQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：vBulletin
- **收录日期**：2018-01-12
- **PoC 状态**：Not yet public

## 描述

DragonByte Technologies vbActivity for vBulletin是苏格兰DragonByte Technologies公司的一款用于vBulletin（开源商业Web论坛程序）的具有投票与评分功能的模块。 DragonByte Technologies vbActivity for vBulletin 3.0.1之前的版本中存在跨站脚本漏洞。远程攻击者可借助actions/nominatemedal.php或actions/requestmedal.php文件中的‘reason’参数利用该漏洞注入任意的Web脚本或HTML。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
