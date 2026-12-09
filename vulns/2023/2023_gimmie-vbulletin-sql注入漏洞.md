---
title: Gimmie vBulletin SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: vbulletin
product: vBulletin
published: '2023-02-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_nP9ve51I2mas6qbn1V0XWMfb9ElbUbDdK3rqzA404mQUqMz7QFKgZi29rteBtmmAwN3RCp-EghY
references: []
---

# Gimmie vBulletin SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_nP9ve51I2mas6qbn1V0XWMfb9ElbUbDdK3rqzA404mQUqMz7QFKgZi29rteBtmmAwN3RCp-EghY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：vBulletin
- **收录日期**：2023-02-12
- **PoC 状态**：Not yet public

## 描述

Gimmie vBulletin是Gimmie开源的一个论坛插件。 Gimmie vBulletin 1.2.2版本存在SQL注入漏洞，该漏洞源于文件trigger_ratethread.php的未知函数存在问题，对参数t/postusername的操作会导致sql注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
