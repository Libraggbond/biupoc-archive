---
title: Yii Framework 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: ''
product: Yii
published: '2018-01-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/97sclz2t5dcEWG9inQENSXWfMlTbmez_jwuIocL64Rc6lK_YJrswX5fyYDj-YN-qzn8RVwqgNxiG4g1a34KkzAk
references: []
---

# Yii Framework 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/97sclz2t5dcEWG9inQENSXWfMlTbmez_jwuIocL64Rc6lK_YJrswX5fyYDj-YN-qzn8RVwqgNxiG4g1a34KkzAk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：Yii
- **收录日期**：2018-01-23
- **PoC 状态**：Not yet public

## 描述

Yii是Yii团队的Yii是Yii团队开发的一套基于组件、用于开发大型Web应用的高性能PHP框架。 Yii Framework 2.0.14之前的2.x版本中存在跨站请求伪造漏洞，该漏洞源于在用户身份更换之后，web/User.php文件的‘switchIdentity’函数没有重新产生跨站请求伪造令牌。攻击者可利用该漏洞执行未授权的操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
