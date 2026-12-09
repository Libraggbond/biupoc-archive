---
title: YII2-CMS 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: Yii
published: '2019-09-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/k4aLs3qCv3sRVlDrZiwKOSWBh0UU5JLvhR9Mw6xesxxsMA6gn_0EARCdGuEK7nH5tDronmfy
references: []
---

# YII2-CMS 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/k4aLs3qCv3sRVlDrZiwKOSWBh0UU5JLvhR9Mw6xesxxsMA6gn_0EARCdGuEK7nH5tDronmfy) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Yii
- **收录日期**：2019-09-09
- **PoC 状态**：Not yet public

## 描述

YII2-CMS是一套基于YII2框架的企业建站内容管理系统。 YII2-CMS v1.0版本中的protectedcoremoduleshomemodelsContact.php文件中存在跨站脚本漏洞。该漏洞源于WEB应用缺少对客户端数据的正确验证。攻击者可利用该漏洞执行客户端代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
