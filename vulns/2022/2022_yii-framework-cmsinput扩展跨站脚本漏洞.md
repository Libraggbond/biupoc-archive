---
title: Yii Framework CmsInput扩展跨站脚本漏洞
cve: ''
severity: 低危
type: XSS
vendor: ''
product: Yii
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bopGUfbyq0FxAxVN1O3QZ0ffadjhci2-pyqrvwsik5kZpMmfGqJb7x1JMySFRzwgL5AzAK1cRpymBn6AcOaPf3DUY0jlNwY9eg
references: []
---

# Yii Framework CmsInput扩展跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bopGUfbyq0FxAxVN1O3QZ0ffadjhci2-pyqrvwsik5kZpMmfGqJb7x1JMySFRzwgL5AzAK1cRpymBn6AcOaPf3DUY0jlNwY9eg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：XSS
- **影响产品**：Yii
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

Yii Framework是Yii团队开发的一套基于组件、用于开发大型Web应用的高性能PHP框架。CmsInput是其中的一个CMS输入扩展插件。 Yii Framework CmsInput扩展中存在跨站脚本漏洞，该漏洞源于程序没有充分过滤用户提交的输入。当用户浏览受影响的网站时，其浏览器将执行攻击者提供的任意脚本代码。这可能导致攻击者窃取基于cookie的身份验证并发起其它攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
