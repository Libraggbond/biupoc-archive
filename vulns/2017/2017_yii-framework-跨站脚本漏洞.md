---
title: Yii Framework 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: Yii
published: '2017-07-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lPnHvhqjGGYPrHrQEDPDLdQxy4gTS1RHIpIazPbKymOy3sdst0FEOC6jTjRxJxMjXdD0UwiNQ1WmcqM
references: []
---

# Yii Framework 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lPnHvhqjGGYPrHrQEDPDLdQxy4gTS1RHIpIazPbKymOy3sdst0FEOC6jTjRxJxMjXdD0UwiNQ1WmcqM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Yii
- **收录日期**：2017-07-22
- **PoC 状态**：Not yet public

## 描述

Yii Framework是Yii团队开发的一套基于组件、用于开发大型Web应用的高性能PHP框架。 Yii Framework 2.0.12版本中的framework/views/errorHandler/exception.php文件存在跨站脚本漏洞，该漏洞源于程序没有正确的处理$exception->errorInfo。远程攻击者可利用该漏洞注入任意的Web脚本或HTML。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
