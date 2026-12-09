---
title: Tapatalk for vBulletin SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: vbulletin
product: Tapatalk
published: '2017-10-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zEXriW7Pf2DXYU-e9Yac0uKnCKS9LF1lJAUTBi8tMuOqcGBJxA1wTwBTG-LrpaxEi9lFU9ALNwAzBgK-Ngr3
references: []
---

# Tapatalk for vBulletin SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zEXriW7Pf2DXYU-e9Yac0uKnCKS9LF1lJAUTBi8tMuOqcGBJxA1wTwBTG-LrpaxEi9lFU9ALNwAzBgK-Ngr3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：Tapatalk
- **收录日期**：2017-10-27
- **PoC 状态**：Not yet public

## 描述

vBulletin是美国Internet Brands和vBulletin Solutions公司共同开发的一款开源的商业Web论坛程序。Tapatalk是Tapatalk公司的一套论坛浏览软件。 Tapatalk for vBulletin 4.9.0及之前的版本和5.x版本至5.2.1版本中存在多个SQL注入漏洞。远程攻击者可通过向mobiquo/functions/中的unsubscribe_forum.php文件和unsubscribe_topic.php文件发送特制的xmlrpc API请求利用该漏洞执行任意的SASQL命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
